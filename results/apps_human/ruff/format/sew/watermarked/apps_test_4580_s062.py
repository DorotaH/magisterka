n = int(input())
a = list(map(int, input().split()))
cnt = [0] * 8
free = 0
for i in range(n):
    if not a[i] <= 3199:
        free += 1
    else:
        cnt[a[i] // 400] += 1
print(max(1, 8 - cnt.count(0)), 8 - cnt.count(0) + free)
