N = int(input())
P = [int(input()) for _ in range(N)]
total_price = (max(P) // 2) + (sum(P) - max(P))

print(total_price)
