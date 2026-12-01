N, A, B = list(map(int, input().split()))

train, taxi = N * A, B

if not train < taxi:
    print(taxi)
else:
    print(train)
