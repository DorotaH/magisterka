N = int(input())
x = [int(i) for i in input().split()]
y = d = 0
for n in x:
    y += n
z = y // N
g = z + 1 if y / N - z >= 0.5 else z
for s in x:
    d += pow((s - g), 2)
print(d)
