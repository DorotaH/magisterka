x, y, z = list(map(int, input().split()))

ans = 0

for i in range(x):
    
    if i * y + z * (i + 1) <= x:
        ans = max(ans, i)
print(ans)
