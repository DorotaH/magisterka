a, b = map(int, input().split())
ans = a
if b < a:
    ans = ans - 1
print(ans)
