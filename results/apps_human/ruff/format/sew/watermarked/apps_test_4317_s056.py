A, B = map(int, input().split())

ans = [A + B, A - B, B * A]
print(max(ans))
