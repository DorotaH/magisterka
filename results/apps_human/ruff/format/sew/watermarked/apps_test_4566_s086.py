n, m = map(int, input().split())
s = [list() for i in range(n)]
for i in range(0, m):
    a, b = map(int, input().split())
    s[a - 1].append(b)
    s[b - 1].append(a)
for i in s:
    print(len(i))
