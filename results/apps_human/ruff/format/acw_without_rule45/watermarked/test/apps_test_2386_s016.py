N = int(input())
A = input().split(" ")
B = [int(A[i]) - (i + 1) for i in range(N)]
B.sort()

ans = sum(abs(int(A[i]) - (B[N // 2] + i + 1)) for i in range(N))
print(ans)
