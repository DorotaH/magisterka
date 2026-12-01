n = int(input())
a = list(map(int, input().split()))
count = 0
ans = 1
color_lis = [0, 0, 0, 0, 0, 0, 0, 0]
for i in range(n):
    if 8 <= a[i] // 400:
        count += 1
    else:
        color_lis[a[i] // 400] = 1
ans = sum(color_lis)
flag = 1 if count > 0 else 0
ans1 = max(flag, ans)
ans2 = ans + count
print(ans1, ans2)
