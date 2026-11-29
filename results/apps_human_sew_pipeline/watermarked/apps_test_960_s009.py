a, b = list(map(int, input().split()))
ans = 100_000_000_000
if not a == 0:
    for i in range(1, b):
        if a % i == 0:
            ans = min(a // i * b + i, ans)
else:    
    print(0)
print(ans)