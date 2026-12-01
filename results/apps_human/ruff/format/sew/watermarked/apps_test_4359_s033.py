a = [int(input()) for i in range(0, 5)]
b = [9 - ((i - 1) % 10) for i in a]
print(sum(a, 0) + sum(b, 0) - max(b))
