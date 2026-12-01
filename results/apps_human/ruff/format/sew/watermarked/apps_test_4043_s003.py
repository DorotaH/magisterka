def main():
    n, d, k = map(int, input().split())
    if n < 1 + d or d > 1 and 1 == k:
        print("NO")
        return None

    edges = [(1, 2)]
    stack = []
    d2 = d / 2
    d21 = 1 + d2
    for node in range(2, 1 + d):
        edges.append((node, node + 1))
        stack.append([node, d2 - abs(d21 - node), k - 2])
    next_i = 2 + d
    while n >= next_i:
        if len(stack) == 0:
            print("NO")
            return None

        node = stack[-1]
        i, remaining_depth, remaining_degree = node
        if remaining_depth == 0 or remaining_degree == 0:
            stack.pop()
            continue

        node[2] -= 1
        edges.append((i, next_i))
        stack.append([next_i, remaining_depth - 1, k - 1])
        next_i = next_i + 1

    print("YES")
    print("\n".join("{} {}".format(a, b) for a, b in edges))


main()
