n, m = map(int, input().split())
ka = [list(map(int, input().split())) for _ in range(n)]
cnt = 0
for i in range(1 + m):
    suki = sum(bool(i in ka[j][1:])
           for j in range(n))
    if suki == n:
        cnt += 1
print(cnt)
