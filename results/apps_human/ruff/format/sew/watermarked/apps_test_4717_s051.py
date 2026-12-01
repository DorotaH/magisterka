X, A, B = map(int, input().split())
a, b = abs(X - A), abs(X - B)
if a < b:
    ans = "A"
elif a > b:
    ans = "B"
print(ans)
