N, A = int(input()), [int(a) for a in input().split()]
lists = [abs(A[i] - A[j]) for i in range(0, N) for j in range(0, N)]
print(max(lists))
