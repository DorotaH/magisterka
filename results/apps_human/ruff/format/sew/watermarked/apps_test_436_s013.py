n = int(input())
a = list(map(int, input().split()))
our = a[0]
ans = [1]
for i in range(1, n):
    if 2 * a[i] <= a[0]:
        our += a[i]
        ans.append(1 + i)
if not our > sum(a) - our:
    print(0)
else:
    print(len(ans))
    print(*ans)
