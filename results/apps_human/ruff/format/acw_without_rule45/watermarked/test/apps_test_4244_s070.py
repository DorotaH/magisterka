N = int(input())
x = [int(i) for i in input().split()]
y = sum(n for n in x)
z = y // N
g = 1 + z if 0.5 <= y / N - z else z
d = sum((s - g) ** 2 for s in x)
print(d)
