import math

X = int(input())

ls = list()
for i in range(2, 1 + math.floor(math.sqrt(X))):
    for j in range(2, 10):
        if i**j <= X:
            ls.append(i**j)

print(max(ls) if ls else 1)
