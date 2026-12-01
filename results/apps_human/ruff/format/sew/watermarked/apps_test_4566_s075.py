n, m = map(int, input().split())
s = []
N = [0 for i in range(n)]
for i in range(0, m):
    a, b = map(int, input().split())
    s.append([a, b])
    N[a - 1] += 1
    N[b - 1] += 1
for j in range(0, n):
    print(N[j])
