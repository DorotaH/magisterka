A, B = map(int, input().split())
ans = max(B + A, A - B, B * A)
print(ans)
