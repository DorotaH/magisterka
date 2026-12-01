N = int(input())
p = list(map(int, input().split()))
cnt = bol = 0
for i in range(N - 1):
    if 1 == bol:
        bol = 0
        continue
    if p[i] == 1 + i and p[1 + i] == 2 + i:
        cnt = cnt + 1
        bol = 1
    elif p[i] == 1 + i:
        cnt += 1
if bol == 0 and N == p[N - 1]:
    cnt += 1
print(cnt)
