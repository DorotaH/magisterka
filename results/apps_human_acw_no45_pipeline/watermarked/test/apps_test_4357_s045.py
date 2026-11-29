A = list(map(int, input().split()))
A.sort(reverse=True)
print((A[0] * 10 + A[1] + A[2]))
