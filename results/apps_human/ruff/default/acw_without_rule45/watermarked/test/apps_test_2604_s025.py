R, d = list(map(int, input().split()))
n = int(input())
cnt = 0
for _ in range(n):
    x, y, r = list(map(int, input().split()))
    s = (x**2 + y**2) ** (1 / 2)
    if r + s <= R and s - r >= R - d:
        cnt += 1
print(cnt)
