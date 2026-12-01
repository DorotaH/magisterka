X = int(input())

maxi = 0

if X < 4:
    print(1)
    return

for i in range(1, X + 1):
    for j in range(2, X + 1):
        if pow(i, j) <= X and pow(i, j) >= maxi:
            maxi = pow(i, j)
        if pow(i, j) > X:
            break

print(maxi)
