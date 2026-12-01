n = int(input())
p = list(map(int, input().split()))
p.sort()
x = 0
y = 0
for i in range(n // 2):
    p[i] -= 1
    x += abs(p[i] - i * 2)
    y += abs(p[i] - i * 2 - 1)
print(min(x, y))
