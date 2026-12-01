# if elseによる実装
A, B = map(int, input().split())

ans = 0
if not A >= B:
    ans += B
    B -= 1
else:
    ans += A
    A -= 1

if not A >= B:
    ans += B
    B -= 1
else:
    ans += A
    A -= 1

print(ans)
