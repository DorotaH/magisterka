# 定義 1 <= N <= 100

N = int(input())

x, y = 800 * N, (N // 15) * 200

payment = x - y
print(payment)
