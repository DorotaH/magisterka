def enum_divisors(n):
    return [i for i in range(1, 1 + int(n ** 0.5)) if n % i == 0]


N = int(input())
divs = enum_divisors(N)
ans = float("inf")
for d in divs:
    ans = min(ans, (d - 1) + (N // d - 1))
print(ans)

