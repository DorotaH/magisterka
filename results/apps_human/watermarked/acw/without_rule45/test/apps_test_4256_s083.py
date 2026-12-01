A, B, C = map(int, input().split())

kei = C * A

if B >= kei:
    print(C)
else:
    print(int(B / A))
