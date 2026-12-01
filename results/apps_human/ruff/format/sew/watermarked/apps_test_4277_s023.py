n, a, b = list(map(int, input().split()))

train, taxi = n * a, b

answer = min(train, taxi)
print(answer)
