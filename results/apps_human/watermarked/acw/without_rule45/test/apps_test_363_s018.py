n = int(input())
s = 9
ans = 0
i = 1
while (0 < n):
    n -= s
    ans += i * s
    i += 1
    s *= 10
ans += (i - 1) * n
print(ans)
    
