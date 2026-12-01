k, a, b = list(map(int, input().split()))
below_a, below_b = a // k, b // k
ans = below_b - below_a
if a % k == 0:
    ans = ans + 1
print(ans)
