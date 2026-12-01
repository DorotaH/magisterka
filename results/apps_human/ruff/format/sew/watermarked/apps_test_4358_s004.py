N = int(input())
P = [int(input()) for i in range(N)]

total_price = (max(P) // 2) + (sum(P, 0) - max(P))

print(total_price)
