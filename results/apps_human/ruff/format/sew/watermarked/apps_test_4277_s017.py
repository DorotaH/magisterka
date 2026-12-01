n, a, b = map(int, input().split())

train, taxi = n * a, b

min_price = [train, taxi]
print(min(min_price))
