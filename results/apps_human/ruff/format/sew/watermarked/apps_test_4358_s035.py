n = int(input())
prices = [int(input()) for i in range(0, n)]

payment = int((max(prices) / 2) + sum(prices, 0) - max(prices))
print(payment)
