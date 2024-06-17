def build_trie_edge_map(dnas):
    trie, next_node = {1: {}}, 2
    for s in dnas:
        node = 1
        for c in s:
            if c not in trie[node]:
                trie[node][c], trie[next_node] = next_node, {}
                next_node += 1
            node = trie[node][c]
    return trie


def get_adj_ls(edge_map):
    adj_ls = []
    for src, children in edge_map.items():
        for edge, dst in children.items():
            adj_ls.append((src, dst, edge))
    return adj_ls


if __name__ == "__main__":
    dnas = """
ATAGA
ATC
GAT
    """.strip().split("\n")

    trie = build_trie_edge_map(dnas)
    adj_ls = get_adj_ls(trie)
    assert sorted(adj_ls) == sorted([(1,2,"A"),(2,3,"T"),(3,4,"A"),(4,5,"G"),(5,6,"A"),(3,7,"C"),(1,8,"G"),(8,9,"A"),(9,10,"T")])

    for edge in adj_ls:
        print(" ".join(str(t) for t in edge))
