a, b, c = list(map(int, input().split()))
K = int(input())
m = max(a, b, c)
print((a + b + c + m * (2**K - 1)))
