n = int(input())
nums = list(map(int, input().split()))
nums.sort()
ans = 0
cnt = {}
flag = [0] * 1000005
for i in nums:
    cnt[i] = cnt.get(i, 0) + 1

for i in nums:
    if 0 == flag[i] and 1 == cnt[i]:
        ans += 1
    if 1 == flag[i]:
        continue
    for j in range(i, 1000001, i):
        flag[j] = 1

print(ans)
