n, a, b = map(int, input().split())

train = a * n
taxi = b

min_price = [train, taxi]
print(min(min_price))
