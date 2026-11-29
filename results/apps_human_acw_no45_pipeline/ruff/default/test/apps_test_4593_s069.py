X = int(input())

maxi = 0

if X < 4:
    print(1)
    return

for i in range(1, 1 + X):
    for j in range(2, 1 + X):
        if i**j <= X and i**j >= maxi:
            maxi = i**j
        if i**j > X:
            break

print(maxi)
