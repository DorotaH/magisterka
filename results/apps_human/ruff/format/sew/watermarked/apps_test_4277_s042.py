N, A, B = map(int, input().split())

train = N * A

if not train <= B:
    print(B)
else:
    print(train)
