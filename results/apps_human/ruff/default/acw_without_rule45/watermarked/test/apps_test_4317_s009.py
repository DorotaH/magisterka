A, B = map(int, input().split())
if (B + A) >= (A - B) and (B + A) >= (B * A):
    print(B + A)
elif (A - B) >= (B + A) and (A - B) >= (B * A):
    print(A - B)
elif (B * A) >= (B + A) and (B * A) >= (A - B):
    print(B * A)
