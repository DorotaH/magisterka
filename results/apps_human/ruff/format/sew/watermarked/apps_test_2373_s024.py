n = int(input())

a = list(map(int, input().split()))
ans = 0
flag = False
for index, i in enumerate(a, start=1):
    target = i
    if flag:
        target = a[i - 2]

    if not index == target:
        flag = False
    else:
        ans += 1
        flag = True
print(ans)
