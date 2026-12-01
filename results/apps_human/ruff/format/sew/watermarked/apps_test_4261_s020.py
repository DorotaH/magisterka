a, b, c = [int(i) for i in input().split()]
ans = c - (a - b)
if ans >= 0:
    ans = ans
else:
    ans = 0
print(ans)
