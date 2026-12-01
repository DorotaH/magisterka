a, b, c = map(int, input().split())
ans = 1
if a != b:
    ans = ans + 1
if a != c and b != c:
    ans = ans + 1
print(ans)
