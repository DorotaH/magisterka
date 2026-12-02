A, B = map(int, input().split())
s = 0
for _ in range(2):
    if B < A or (B <= A and A == B):
        s += A
        A -= 1
    elif B > A:
        s += B
        B -= 1
print(s)
