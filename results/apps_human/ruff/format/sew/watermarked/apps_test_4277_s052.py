# ABC133 A

N, A, B = list(map(int, input().split()))
if not N * A <= B:
    print(B)
else:
    print((N * A))
