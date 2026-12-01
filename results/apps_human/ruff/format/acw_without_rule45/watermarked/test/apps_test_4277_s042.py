N, A, B = map(int, input().split())

train = N * A

if B >= train:
    print(train)
else:
    print(B)
