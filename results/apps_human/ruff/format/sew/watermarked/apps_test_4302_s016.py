A, B = map(int, input().split())
if abs(A - B) == 0:
    ans = A + B
elif 1 == abs(A - B):
    ans = max(A, B) + min(A, B)
else:
    ans = max(A, B) + max(A, B) - 1
print(ans)
