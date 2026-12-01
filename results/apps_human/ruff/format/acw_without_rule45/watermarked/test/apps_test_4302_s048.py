A, B = map(int, input().split())

# 以下を出力する
# A > B => A + (A − 1)
# A < B => B + (B − 1)
# A = B => A + B
if B < A:
    print(2 * A - 1)
elif A == B:
    print(B + A)
else:
    print(B * 2 - 1)
