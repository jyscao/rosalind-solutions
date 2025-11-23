from utils import parse_newick_to_edge_map


def get_dist_for_node_pair(edge_map, node_pair):
    src, dst = node_pair
    stk = [(src, 0, None)]
    while stk:
        node, dist, prev = stk.pop()
        if node == dst:
            return dist
        for nbr in edge_map[node]:
            if nbr != prev:
                stk.append((nbr, dist + 1, node))
    return -1


if __name__ == "__main__":
    data = """
(cat)dog;
dog cat

(dog,cat);
dog cat
    """
    tree_data = [[nwck.strip(), tuple(nodes.split())] for (nwck, nodes) in
        (sample.split("\n") for sample in data.strip().split("\n\n"))]

    dists = []
    for nwck, node_pair in tree_data:
        tree_edges = parse_newick_to_edge_map(nwck)
        dists.append(get_dist_for_node_pair(tree_edges, node_pair))
    assert dists == [1, 2]

    print(" ".join(str(d) for d in dists))


# TODO: also solve by counting the imbalance in the parentheses
