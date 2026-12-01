N = int(input())
A = list(map(int, input().strip().split()))

d = dict()

for n in range(0, N):
    if not d.get(A[n]) == None:
        d[A[n]] += 1
    else:
        d[A[n]] = 1

d = sorted(list(d.items()), reverse=True)

cnt = ans = 0
for i in range(0, len(d)):
    if not cnt == 0:
        if d[i][1] >= 2:
            ans = temp * d[i][0]
            break
    else:
        if d[i][1] >= 4:
            ans = d[i][0] ** 2
            break
        elif d[i][1] >= 2:
            temp = d[i][0]
            cnt += 1
print(ans)
