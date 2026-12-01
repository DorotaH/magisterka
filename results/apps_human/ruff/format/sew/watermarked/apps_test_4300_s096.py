n = int(input())

oisi = list(map(int, input().split()))

total = 0
for i in range(0, n - 1):
    for j in range(1 + i, n):
        total += oisi[j] * oisi[i]

print(total)
