n = int(input())
ar = list(map(int, input().split()))
x = ar[0]
ans = [1]
s = sum(ar)
s2 = x
for i in range(1, n):
    if 2 * ar[i] <= x:
        ans.append(1 + i)
        s2 += ar[i]
if not (2 * s2 > s):
    print(0)
else:
    print(len(ans))
    print(*ans)
