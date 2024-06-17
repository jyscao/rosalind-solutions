def parse_newick_to_edge_map(newick):
    from collections import defaultdict

    assert newick[-1] == ";"
    tree = parse_tree_expr(newick[:-1])

    edge_map = defaultdict(list)
    def _map_edges(tree, parent):
        name, children = tree.popitem()
        if parent:
            edge_map[parent].append(name)
            edge_map[name].append(parent)
        if children:
            for subtree in children:
                _map_edges(subtree, name)
    _map_edges(tree, None)
    return edge_map


def parse_tree_expr(tree_expr):
    from uuid import uuid4
    from string import ascii_letters

    NAME_CHARS = ascii_letters + "_"

    # these cases necessarily indicate labeled leaf nodes
    if tree_expr == "":
        return {str(uuid4()): None}
    elif all(c in NAME_CHARS for c in tree_expr):
        return {tree_expr: None}

    assert tree_expr[0] == "("  # ensure subtree is an internal (since it's not a leaf)
    node_name, st_expr, depth = "", "", 0
    for c in tree_expr:
        depth += 1 if c == "(" else -1 if c == ")" else 0

        if depth == 1 and c in "( " or depth == 0 and c == ")":
            continue            # skip the surrounding parens & spaces at the top-level
        elif depth == 0 and c in NAME_CHARS:
            node_name += c      # this must be the internal node's name/label at the end
        elif depth == 1 and c == ",":
            st_expr += "|"      # these are the delimiters for the top-level subtrees
        else:
            st_expr += c

    return {(node_name if node_name else str(uuid4())):
            [parse_tree_expr(sub_expr) for sub_expr in st_expr.split("|")]}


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
    tree_data = [[nwck, tuple(nodes.split())] for (nwck, nodes) in
        (sample.split("\n") for sample in data.strip().split("\n\n"))]

    dists = []
    for nwck, node_pair in tree_data:
        tree_edges = parse_newick_to_edge_map(nwck)
        dists.append(get_dist_for_node_pair(tree_edges, node_pair))
    assert dists == [1, 2]

    print(" ".join(str(d) for d in dists))
