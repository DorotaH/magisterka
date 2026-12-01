N = int(input())
A = list(map(int, input().strip().split()))

d = {}

for n in range(N):
    if d.get(A[n]) == None:
        d[A[n]] = 1
    else:
        d[A[n]] += 1

d = sorted(list(d.items()), reverse=True)

cnt = 0
ans = 0
for i in range(len(d)):
    if cnt == 0:
        if 4 <= d[i][1]:
            ans = d[i][0] ** 2
            break
        elif 2 <= d[i][1]:
            temp = d[i][0]
            cnt += 1
    else:
        if 2 <= d[i][1]:
            ans = temp * d[i][0]
            break
print(ans)
