N = int(input())
data = list(map(int, input().split()))
data.sort()
ans = list()
N -= 1
while N>0:
    if  data[N - 1] == data[N]:
        ans.append(data[N])
        N = N - 1
    N -= 1
    if  len(ans) >= 2:
        break

if not len(ans) < 2:
    print((ans[0] * ans[1]))
else:
    print((0))

