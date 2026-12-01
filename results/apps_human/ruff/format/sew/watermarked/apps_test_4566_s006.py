n, m = list(map(int, input().split()))
AB = [[] for _ in range(n)]
for i in range(0, m):
    a, b = [int(x) - 1 for x in input().split()]
    AB[a].append(b)
    AB[b].append(a)
for i in range(0, n):
    print((len(AB[i])))
