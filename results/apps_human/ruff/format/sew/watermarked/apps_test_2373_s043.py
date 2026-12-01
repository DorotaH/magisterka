n = int(input())
p = [int(x) for x in input().rstrip().split()]

cnt = 0
for i in range(n - 1):
    if p[i] == 1 + i:
        now = p[1 + i]
        p[1 + i] = p[i]
        p[i] = now
        cnt = cnt + 1
if n == p[n - 1]:
    cnt += 1

print(cnt)
