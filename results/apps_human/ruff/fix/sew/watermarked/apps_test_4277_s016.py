n, a, b = list(map(int, input().split()))

train, taxi = n * a, b

if not train < taxi:
    print(taxi)
else:
    print(train)

