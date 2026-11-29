n, x = map(int, input().split())

l = 101 * [1]

for v in map(int, input().split()):
    l[v] = 0

ans = sum(l[i] for i in range(x)) + int(not l[x])
print(ans)
