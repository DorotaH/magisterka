N = int(input())
L = list(map(int, input().split()))
sum = 0

for x in range(N):
    for y in range(1 + x, N):
        sum += L[x] * L[y]
print(sum)
