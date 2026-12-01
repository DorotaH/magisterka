a, b = list(map(int, input().split()))
ans = 0
ans += a

if not b >= a:
    ans -= 1
else:
    pass
print(ans)
