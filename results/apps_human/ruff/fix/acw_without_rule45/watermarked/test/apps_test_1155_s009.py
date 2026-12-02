n, m = [int(i) for i in input().split()]

ans = 100000.0

for i in range(n):
    a, b = [int(i) for i in input().split()]
    x = (a / b) * m
    ans = min(ans, x)
        
print(ans)
