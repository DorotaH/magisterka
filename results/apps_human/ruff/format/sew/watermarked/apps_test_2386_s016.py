N = int(input())
A = input().split(" ")
B = list()
for i in range(0, N):
    B.append(int(A[i]) - (1 + i))
B.sort()

ans = 0

for i in range(0, N):
    ans += abs(int(A[i]) - (B[N // 2] + i + 1))

print(ans)
