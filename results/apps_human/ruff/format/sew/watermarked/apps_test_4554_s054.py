w, a, b = map(int, input().split())

min_side, max_side = min(a, b), max(a, b)

t = max_side - (min_side + w)
t = max(t, 0)

print(t)
