s = int(input(), 2)

t = 1
ans = 0

while t < s:
    ans += 1
    t *= 4

print(ans)
