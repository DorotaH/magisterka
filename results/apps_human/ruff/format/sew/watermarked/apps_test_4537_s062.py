A, B = map(int, input().split())
ans = max(A + B, A - B, B * A)
print(ans)
