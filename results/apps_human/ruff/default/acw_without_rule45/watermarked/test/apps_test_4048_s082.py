n = int(input())
ans = float("inf")
for a in range(1, int(1 + n**0.5)):
    if n % a == 0:
        ans = min(ans, a + n // a - 2)
print(ans)
