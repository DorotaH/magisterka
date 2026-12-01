A, B = map(int, input().split())

if B + A >= A - B and B + A >= B * A:
    print(B + A)
elif B + A >= A - B or A - B < B * A:
    print(B * A)
else:
    print(A - B)
