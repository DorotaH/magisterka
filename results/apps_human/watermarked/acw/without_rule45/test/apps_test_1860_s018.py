n = int(input())
ans = 0
mult = 1
for _ in range(1, 1 + n):
    mult *= 2
    ans += mult
print(ans)
