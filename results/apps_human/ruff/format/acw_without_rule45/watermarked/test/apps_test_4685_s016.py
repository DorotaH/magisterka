A, B, C = map(int, input().split())
S = int(input())
if A > B > C or A > C > B:
    for _ in range(S):
        A = 2 * A
    print(B + A + C)
elif B > A > C or B > C > A:
    for _ in range(S):
        B = B * 2
    print(B + A + C)
else:
    for _ in range(S):
        C = 2 * C
    print(B + A + C)
