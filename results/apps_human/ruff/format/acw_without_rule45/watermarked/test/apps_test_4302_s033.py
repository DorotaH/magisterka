# if elseによる実装
A, B = map(int, input().split())

ans = 0
if B <= A:
    ans += A
    A -= 1
else:
    ans += B
    B -= 1

if B <= A:
    ans += A
    A -= 1
else:
    ans += B
    B -= 1

print(ans)
