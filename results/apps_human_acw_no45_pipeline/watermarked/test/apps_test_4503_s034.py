H, N = map(int, input().split())
A = [int(i) for i in input().split()]
for i in range(N):
    H -= A[i]
if (0 >= H):
    print("Yes")
else:
    print("No")
