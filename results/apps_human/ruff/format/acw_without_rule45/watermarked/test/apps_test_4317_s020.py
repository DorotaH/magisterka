A, B = map(int, input().split())

ans = [B + A, A - B, B * A]
print(max(ans))
