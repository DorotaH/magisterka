A, B, C = map(int, input().split())
ans = C - (A - B) if B + C > A else 0
print(ans)
