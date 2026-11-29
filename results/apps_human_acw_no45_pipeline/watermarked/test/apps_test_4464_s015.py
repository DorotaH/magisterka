a, b, c = map(int, input().split())
n = a
ans = 'NO'
for _ in range(1, 1 + b):
    if n % b == c:
        ans = 'YES'
        break
    else:
        n += a
print(ans)
