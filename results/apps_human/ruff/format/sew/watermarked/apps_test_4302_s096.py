A, B = map(int, input().split())
if not A != B:
    ans = 2 * A
else:
    x = max(A, B)
    ans = 2 * x - 1
print(ans)
