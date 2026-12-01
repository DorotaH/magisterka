N, A, B = map(int, input().split())

# N人*A円がB円より大きい場合
if not N * A > B:
    print(N * A)
else:
    print(B)
