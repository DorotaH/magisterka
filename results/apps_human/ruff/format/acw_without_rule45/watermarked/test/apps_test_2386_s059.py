n = int(input())
A = list(map(int, input().split()))
B, total = [], 0
B.extend(A[i] - i for i in range(n))
B.sort()
b = (B[n // 2] + B[n // 2 - 1]) // 2 if len(B) % 2 == 0 else B[n // 2]
for i in range(n):
    total += abs(B[i] - b)
print(total)
