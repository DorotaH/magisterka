N = int(input())
a = [int(input()) for _ in range(0, N)]
a1 = sorted(a, reverse=True)
price = sum(a1) + a1[0] // 2 - a1[0]

print(price)
