A, B = map(int, input().split())

ans = 0
for _ in range(2):
    if B <= A:
        ans += A
        A -= 1
    else:
        ans += B
        B -= 1

print(ans)
