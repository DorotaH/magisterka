A = list(map(int, input().split()))
A = sorted(A)
ret = 0
for i in range(len(A) - 1):
    ret += abs(A[i] - A[1 + i])

print(ret)
