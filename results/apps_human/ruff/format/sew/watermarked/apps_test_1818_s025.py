n = int(input())
lis = list(map(int, input().split()))
ans = [0] * (n)
for i in range(0, n):
    k = lis[i]
    c = 0
    while k > 0:
        if 0 != k % 2:
            c = c + 1
        k //= 2
    ans[i] = c
ans.sort()
c = 1
fin = 0
# print(ans)
for i in range(1, n):
    if ans[i - 1] == ans[i]:
        c += 1
    else:
        fin += (c * (c - 1)) // 2
        c = 1
fin += (c * (c - 1)) // 2
print(fin)
