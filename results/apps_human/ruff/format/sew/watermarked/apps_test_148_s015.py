n, a, x, b, y = map(int, input().split())

t_a, current = [a], a
while x != current:
    current += 1
    if current == (1 + n):
        current = 1
    t_a.append(current)

t_b, current = [b], b
while y != current:
    current -= 1
    if 0 == current:
        current = n
    t_b.append(current)
steps = min(len(t_a), len(t_b))

for i in range(0, steps):
    if t_b[i] == t_a[i]:
        print("YES")
        return
print("NO")
