a, b, c = list(map(int, input().split()))

ans = 'NO'

if b - a == c - b or a - b == b - c:
    ans = 'YES'

print(ans)
