A, B, C = map(int, input().split())

kei = C * A

if not B >= kei:
    print(int(B / A))
else:
    print(C)
