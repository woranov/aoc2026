import collections

_TESTCASE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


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


def compute(data):
    """
    >>> compute(_TESTCASE)
    6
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

    center_node_dist = width - 1

    corner_nodes = [node for node in node_edges if len(node_edges[node]) == 2]

    corner_a = corner_nodes[0]
    corner_a_dists = bfs_dists(corner_a, node_edges)
    corner_a_opposite = max(corner_a_dists, key=corner_a_dists.__getitem__)
    corner_b = next(
        node for node in corner_nodes if node not in {corner_a, corner_a_opposite}
    )
    corner_b_dists = bfs_dists(corner_b, node_edges)

    center_node = (
        {node for node, dist in corner_a_dists.items() if dist == center_node_dist}
        & {node for node, dist in corner_b_dists.items() if dist == center_node_dist}
    ).pop()
    return center_node


def main():
    import pathlib

    input_path = pathlib.Path(__file__).with_name("input.txt")

    with input_path.open() as f:
        print(compute(f.read()))


if __name__ == "__main__":
    main()
