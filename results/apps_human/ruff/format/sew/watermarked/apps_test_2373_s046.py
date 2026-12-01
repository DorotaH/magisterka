n = int(input())
pp = list(map(int, input().split()))
cnt = 0

for i in range(n - 1):
    if pp[i] == 1 + i:
        pp[i], pp[1 + i] = pp[1 + i], pp[i]
        cnt = cnt + 1

if n == pp[-1]:
    cnt += 1

print(cnt)
