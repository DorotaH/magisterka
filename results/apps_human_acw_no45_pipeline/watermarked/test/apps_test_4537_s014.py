def LI():
    return list(map(int, input().split()))


A, B = LI()
print((max(B + A, A - B, B * A)))
