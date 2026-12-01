n = int(input())
max_price = 0
prices = []

for _i in range(n):
    price = int(input())
    prices.append(price)
    max_price = max(max_price, price)
print(sum(prices) - max_price // 2)
