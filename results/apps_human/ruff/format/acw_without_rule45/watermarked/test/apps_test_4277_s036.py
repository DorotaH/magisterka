N, A, B = list(map(int, input().split()))

train = N * A
taxi = B

if taxi > train:
    print(train)
else:
    print(taxi)
