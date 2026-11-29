n = int(input())
t = [tuple(map(int, input().split())) for _ in range(n)]

m = max(t)
d = m[0] * 2 + len(bin(m[1])) - 1

t = sorted([i for i in t if i[0] * 2 + len(bin(i[1])) > d])
p, k = t[0][0], t[0][1] - 1

for i in range(1, len(t)):
    p, k = t[i][0], max(t[i][1] - 1, k >> 2 * (t[i][0] - p))

print(p + (1 + len(bin(k))) // 2 - 1)
