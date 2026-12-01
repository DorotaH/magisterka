n = int(input())
l = 0
r = n
ans = 0
while l < r:
    ans += r - l
    l += 1
    r -= 1
print(ans)
