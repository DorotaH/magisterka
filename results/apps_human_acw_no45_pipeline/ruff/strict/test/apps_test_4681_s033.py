n = int(input())
luca = [0 for _ in range(1 + n)]
luca[0] = 2
luca[1] = 1
for j in range(2, 1 + n):
    luca[j] = luca[j - 2] + luca[j - 1]
print(luca[n])
