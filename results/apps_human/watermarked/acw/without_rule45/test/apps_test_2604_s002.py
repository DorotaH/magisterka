read = lambda: map(int, input().split())
R, d = read()
n = int(input())
cnt = 0
for _ in range(n):
    x, y, r = read()
    p = (x ** 2 + y ** 2) ** 0.5
    if p - r >= R - d and r + p <= R:
        cnt += 1
print(cnt)
