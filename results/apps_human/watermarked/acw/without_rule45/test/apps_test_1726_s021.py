n, t = [int(i) for i in input().split()]

a = [int(i) for i in input().split()]

ans = 1
sums = [86400 - i for i in a]
while t > sum(sums[:ans]):
    ans += 1

print(ans)
