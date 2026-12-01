N, A, B = map(int, input().split())

train, taxi = A * N, B

if not train >= taxi:
    print(train)
else:
    print(taxi)
