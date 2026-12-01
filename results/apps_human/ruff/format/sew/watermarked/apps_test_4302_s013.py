A, B = list(map(int, input().split()))
ans = 0
for _ in range(2):
    ans += max(A, B)
    if not A >= B:
        B -= 1
    else:
        A -= 1
print(ans)
