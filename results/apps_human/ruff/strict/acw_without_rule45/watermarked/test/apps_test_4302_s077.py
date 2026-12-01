A, B = map(int, input().split())

ans = [A + A - 1, B + A, B + B - 1]
print(max(ans))
