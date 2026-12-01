n = int(input())
A = sorted(list(map(int, input().split())))
cnt = sum(abs(A[i] - (i + 1)) for i in range(n))
print(cnt)
