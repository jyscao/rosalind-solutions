def get_edges_map(edge_ls):
    from collections import defaultdict

    edge_map = defaultdict(list)
    for a, b in edge_ls:
        edge_map[a].append(b)
        edge_map[b].append(a)

    return edge_map


def get_tree_clusters_and_visited_nodes(N, edge_map):
    clusters, visited = [], set()
    while len(visited) < N:

        node_stk = []
        for node in edge_map.keys():
            if node not in visited:
                node_stk.append(node)
                break
        else:
            break

        curr_cluster = set()
        while node_stk:
            curr_node = node_stk.pop()

            if curr_node in visited:
                continue

            for nbr in edge_map[curr_node]:
                curr_cluster.add(nbr)
                node_stk.append(nbr)

            visited.add(curr_node)
            curr_cluster.add(curr_node)

        clusters.append(curr_cluster)

    return clusters, visited


if __name__ == "__main__":
    data = """
10
1 2
2 8
4 10
5 9
6 10
7 9
    """

    nstr, *edges_raw = data.strip().split("\n")
    N, edge_ls = int(nstr), [tuple(int(v) for v in edge.split(" ")) for edge in edges_raw]
    edge_map = get_edges_map(edge_ls)

    tree_clusters, visited = get_tree_clusters_and_visited_nodes(N, edge_map)
    unvisited_nodes = set(range(1, N + 1)).difference(visited)

    n_clusters, n_bare_nodes = len(tree_clusters), len(unvisited_nodes)
    min_edges_req = n_clusters + n_bare_nodes - 1
    assert min_edges_req == 3

    print(n_clusters, n_bare_nodes, min_edges_req)
