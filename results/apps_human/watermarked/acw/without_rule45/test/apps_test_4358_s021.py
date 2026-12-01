N = int(input())
a = [int(input()) for _ in range(0, N)]
price = sum(a) + max(a) // 2 - max(a)

print(price)

