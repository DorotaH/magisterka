A, B = map(int, input().split())
ans = 0
if B > A:
    ans += B
    B -= 1
else:
    ans += A
    A -= 1
if B > A:
    ans += B
    B -= 1
else:
    ans += A
    A -= 1
print(ans)
