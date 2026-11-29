eps = 1e-9
n, T = map(int, input().split())
a = [*map(int, input().split())]
t = [*map(int, input().split())]
l = sorted(zip(t, a))


S = sum(y * x for x, y in l)
V = sum(a)
while l and (S - T * V) > V * eps and T < l[-1][0]:
    x, y = l.pop()
    d = min(y, (S - T * V) / (x - T))
    S -= x * d
    V -= d

l.reverse()
while l and (T * V - S) > V * eps and T > l[-1][0]:
    x, y = l.pop()
    d = min(y, (T * V - S) / (T - x))
    S -= x * d
    V -= d

print(round(V, 7) if abs(S  - T * V) <= V * eps else 0)
