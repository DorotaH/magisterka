import networkx as nx

H, W = map(int, input().split())
a = [input() for _ in range(H)]
INF = 10**20

G = nx.Graph()
G.add_nodes_from(range(0, W + H + 2))
for i in range(H):
    for j in range(W):
        if a[i][j] == "o":
            G.add_edge(i + 1, H + j + 1, capacity=1)
        if a[i][j] == "S":
            G.add_edge(0, i + 1, capacity=INF)
            G.add_edge(0, H + j + 1, capacity=INF)
        if a[i][j] == "T":
            G.add_edge(W + H + 1, i + 1, capacity=INF)
            G.add_edge(W + H + 1, H + j + 1, capacity=INF)

flow_value, flow_dict = nx.maximum_flow(G, 0, W + H + 1)
print(flow_value if flow_value < INF else -1)
