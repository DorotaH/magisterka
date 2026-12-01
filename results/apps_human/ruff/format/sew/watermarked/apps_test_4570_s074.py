# A - Parking
# N A B

N, A, B = list(map(int, input().split()))

# A * N < B ⇔ B

if not (N * A) < B:
    print(B)
else:
    print((N * A))
