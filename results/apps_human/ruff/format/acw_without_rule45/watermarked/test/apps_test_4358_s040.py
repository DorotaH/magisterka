N = int(input())

prices = [int(input()) for _ in range(N)]
prices.append(max(prices) // 2)
prices.remove(max(prices))

print(sum(prices))
