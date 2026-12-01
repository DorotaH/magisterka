N = int(input())
D = list(map(int, input().split()))
Sum = 0

for i in range(0, N - 1):
    for j in range(1 + i, N):
        A = D[j] * D[i]
        Sum += A

print(Sum)
