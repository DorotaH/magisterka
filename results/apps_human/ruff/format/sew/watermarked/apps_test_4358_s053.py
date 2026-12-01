n = int(input())
max_price = 0
prices = list()

for _i in range(n):
    price = int(input())
    prices.append(price)
    if price > max_price:
        max_price = price

print(sum(prices) - (max_price // 2))
