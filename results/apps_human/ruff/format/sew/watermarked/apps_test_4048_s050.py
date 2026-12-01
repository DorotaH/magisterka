n = int(input())
ans = float("inf")

for i in range(1, int(n**0.5) + 1):
    if 0 == n % i:
        j = n // i
        ans = min(ans, i - 1 + j - 1)

print(ans)
