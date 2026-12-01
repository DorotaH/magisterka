N = int(input())
L = list(map(int, input().split()))
sum = 0

for x in range(0, N):
    for y in range(1 + x, N):
        sum += L[y] * L[x]
print(sum)
