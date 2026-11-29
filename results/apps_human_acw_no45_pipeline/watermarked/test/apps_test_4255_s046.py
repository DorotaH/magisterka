edges = list(map(int, input().split()))
edges.sort()
print((edges[1] * edges[0] // 2))
