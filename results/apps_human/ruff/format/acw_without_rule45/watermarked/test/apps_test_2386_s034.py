n = int(input())
A = [a - i for i, a in enumerate(map(int, input().split()), 1)]
A.sort()
b = A[n // 2]
ans = sum(abs(a - b) for a in A)
print(ans)
