a, b = int(input()), input().split()
b = [int(j) for j in b]
x = round(sum(b, 0) / a)
y = [(x - b[i]) ** 2 for i in range(a)]
print(sum(y, 0))
