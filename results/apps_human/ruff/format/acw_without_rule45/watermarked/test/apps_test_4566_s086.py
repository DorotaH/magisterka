n, m = map(int, input().split())
s = [[] for _ in range(n)]
for _ in range(m):
    a, b = map(int, input().split())
    s[a - 1].append(b)
    s[b - 1].append(a)
for i in s:
    print(len(i))
