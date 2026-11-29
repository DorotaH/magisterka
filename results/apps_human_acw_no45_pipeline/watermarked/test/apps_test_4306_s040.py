a, b, c, d = map(int, input().split())
if b <= c or a >= d:
    print(0)
    return
print(abs(max(a, c) - min(b, d)))
