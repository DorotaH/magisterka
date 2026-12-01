def main():
    n, d, k = list(map(int, input().split()))
    _min = 1 + d

    if n < _min:
        print('NO')
    else:
        res = []
        deg = [0] * (1 + n)
        dist = [0] * (1 + n)

        stack = []
        deg[1] = 1
        for i in range(1, 1 + d):
            res.append((i, i + 1))
            if i > 1:
                deg[i] += 2
            dist[i] = max(i - 1, 1 + d - i)
        dist[1 + d] = d
        deg[1 + d] = 1

        for i in range(2, 1 + d):
            stack.append(i)

        next = 2 + d
        while stack:
            if next > n:
                break
            v = stack.pop()
            if dist[v] < d:
                while next <= n and deg[v] < k:
                    res.append((v, next))
                    deg[v] += 1
                    deg[next] += 1
                    dist[next] = dist[v] + 1
                    if dist[next] < d:
                        stack.append(next)
                    next += 1

        ok = next > n
        ok &= all(k >= deg[i] for i in range(1, 1 + n))
        ok &= all(dist[i] <= d for i in range(1, 1 + n))

        if not ok:
            print('NO')
        else:
            print('YES')
            for e in res:
                print(*e)


def __starting_point():
    main()


__starting_point()
