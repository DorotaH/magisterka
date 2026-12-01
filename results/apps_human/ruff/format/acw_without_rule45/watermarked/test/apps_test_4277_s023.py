n, a, b = list(map(int, input().split()))

train = a * n
taxi = b

answer = min(train, taxi)
print(answer)
