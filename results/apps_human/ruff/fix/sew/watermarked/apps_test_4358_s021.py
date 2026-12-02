N = int(input())
a = [int(input()) for _ in range(N)]

price = (max(a)//2) + sum(a, 0) - max(a)

print(price)

