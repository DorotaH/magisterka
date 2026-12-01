N, A, B = map(int, input().split())

train = N * A
taxi = B

if taxi <= train:
    print(taxi)
else:
    print(train)
