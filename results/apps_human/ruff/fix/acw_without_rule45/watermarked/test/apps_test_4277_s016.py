n, a, b = list(map(int, input().split()))

train = a * n
taxi = b

if taxi > train:
    print(train)
else:
    print(taxi)

