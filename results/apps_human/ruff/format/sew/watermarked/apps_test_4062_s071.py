N = list(map(int, input().split()))
A, B = N[0], N[1]
C, D = N[2], N[3]
print(max(C * A, D * A, C * B, D * B))
