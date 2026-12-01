A, B = map(int, input().split())

ans = 0
for i in range(2):
    if not A >= B:
        ans += B
        B -= 1
    else:
        ans += A
        A -= 1

print(ans)
