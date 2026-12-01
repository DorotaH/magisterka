
def construct_tree(n, d, k):
    nodes = []
    edges = []

    if d > n - 1:
        return None

    if k == 1 and 2 < n:
        return None

    for i in range(1, 2 + d):
        current_deg = k - 1 if i in [1, 1 + d] else k - 2
        current_depth =  min(i - 1, d - i + 1)
        if current_depth and current_deg:
            nodes.append([i, min(i - 1, d - i + 1), current_deg])
        if i < 1 + d:
            edges.append([i, i + 1])

    current_nodes_count = 2 + d
    pos = 0
    while current_nodes_count < 1 + n:

        if len(nodes) <= pos:
            return None

        current = nodes[pos]

        if not current[2]:
            pos += 1
            if pos == len(nodes):
                break
            continue

        if current[1] - 1 and k - 1:
            nodes.append([current_nodes_count, current[1] - 1, k - 1])
        edges.append([current[0], current_nodes_count])
        current[2] -= 1
        current_nodes_count += 1

    return edges if current_nodes_count == 1 + n else None



n, d, k = [int(val) for val in input().split()]
edges = construct_tree(n, d, k)
if edges:
    print('YES')
    print('\n'.join(['{0} {1}'.format(e[0], e[1]) for e in edges]))
else:
    print('NO')

