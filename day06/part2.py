import collections
import itertools

_TESTCASE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
_TESTCASE_ANCHORS = ((11, 20), (10, 22), (12, 20))
_TESTCASE_TARGET_NODE = 7


ANCHOR_COORDS = ((47, 30), (29, 59), (56, 35))
TARGET_NODE = 2026


def bfs_dists(start_node: int, node_edges: dict[int, set[int]]) -> dict[int, int]:
    dists: dict[int, int] = {start_node: 0}
    pending = [start_node]

    while pending:
        node = pending.pop(0)
        dist = dists[node]

        for neighbor in node_edges[node]:
            if neighbor not in dists:
                dists[neighbor] = dist + 1
                pending.append(neighbor)

    return dists


def rot90(coord: tuple[int, int], anchor_pos: tuple[int, int]) -> tuple[int, int]:
    x, y = coord
    anchor_x, anchor_y = anchor_pos
    return anchor_x - (y - anchor_y), anchor_y + (x - anchor_x)


def flip(coord: tuple[int, int], center_y: int) -> tuple[int, int]:
    x, y = coord
    return x, 2 * center_y - y


def candidate_coords_from_manhattan_dist(
    coord: tuple[int, int], manhattan_dist: int
) -> set[tuple[int, int]]:
    x, y = coord
    candidates = set[tuple[int, int]]()

    for dx in range(-manhattan_dist, manhattan_dist + 1):
        dy = manhattan_dist - abs(dx)
        candidates.add((x + dx, y + dy))
        candidates.add((x + dx, y - dy))

    return candidates


def compute(
    data,
    anchor_coords: tuple[
        tuple[int, int], tuple[int, int], tuple[int, int]
    ] = ANCHOR_COORDS,
    target_node: int = TARGET_NODE,
):
    """
    >>> compute(_TESTCASE, anchor_coords=((11, 20), (10, 22), (12, 20)), target_node=7)
    '12,22'
    """

    node_edges: dict[int, set[int]] = collections.defaultdict(set)

    for line in data.strip().splitlines():
        left_s, right_s = line.split("-")
        all_right_s = right_s.split(",")

        left_node = int(left_s)

        for right_node in map(int, all_right_s):
            node_edges[left_node].add(right_node)
            node_edges[right_node].add(left_node)

    nodes_n = len(node_edges)
    width = int(nodes_n**0.5)

    corner_nodes = [node for node in node_edges if len(node_edges[node]) == 2]

    corner_a = corner_nodes[0]
    corner_a_dists = bfs_dists(corner_a, node_edges)
    corner_c = max(corner_a_dists, key=corner_a_dists.__getitem__)
    corner_b = next(node for node in corner_nodes if node not in {corner_a, corner_c})
    corner_b_dists = bfs_dists(corner_b, node_edges)
    corner_d = next(
        node for node in corner_nodes if node not in {corner_a, corner_b, corner_c}
    )

    positions = {
        corner_a: (0, 0),
        corner_b: (0, width - 1),
        corner_c: (width - 1, width - 1),
        corner_d: (width - 1, 0),
    }

    #  a ----- d
    #  |       |
    #  |       |
    #  |    x  |
    #  |       |
    #  b ----- c

    for x in range(width):
        for y in range(width):
            if (x, y) in positions.values():
                continue

            candidate_nodes = {
                node
                for node in node_edges
                if corner_a_dists[node] == x + y
                and corner_b_dists[node] == x + (width - 1 - y)
            }
            assert len(candidate_nodes) == 1
            positions[candidate_nodes.pop()] = (x, y)

    dx, dy = (
        anchor_coords[0][0] - positions[1][0],
        anchor_coords[0][1] - positions[1][1],
    )

    for node, (x, y) in positions.copy().items():
        positions[node] = (x + dx, y + dy)

    for should_flip, rot_times in itertools.product([False, True], range(4)):
        transformed = (
            dict(
                zip(
                    positions.keys(),
                    [flip(coord, anchor_coords[0][1]) for coord in positions.values()],
                )
            )
            if should_flip
            else positions.copy()
        )
        for _ in range(rot_times):
            transformed = {
                node: rot90(coord, anchor_pos=anchor_coords[0])
                for node, coord in transformed.items()
            }
        if all(
            transformed[node] == anchor_coord
            for node, anchor_coord in zip([1, 2, 3], anchor_coords)
        ):
            positions = transformed
            break
    else:
        assert False, "no transform found"

    target_x, target_y = positions[target_node]
    return f"{target_x},{target_y}"


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
