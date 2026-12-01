a = [int(input()) for _ in range(5)]
b = [9 - (i - 1) % 10 for i in a]
print(sum(b) + sum(a) - max(b))
