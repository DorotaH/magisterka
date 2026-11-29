n = int(input())
l = list(map(int, input().split()))

cnt_m = float('inf')
for i in range(1, 101):
    cnt = sum((l[j] - i) ** 2 for j in range(n))
    cnt_m = min(cnt_m, cnt)

print(cnt_m)
