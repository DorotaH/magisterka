A, B, C, D = map(int, input().split())
if A > D or C > B:
    print(0)
    return
if C > A:
    A = C
if B > D:
    B = D
print(B - A)
