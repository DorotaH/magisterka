n = int(input())
prices = [int(input()) for _ in range(n)]
payment = int(sum(prices) + max(prices) / 2 - max(prices))
print(payment)
