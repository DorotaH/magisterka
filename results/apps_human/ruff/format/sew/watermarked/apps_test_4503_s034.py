H, N = map(int, input().split())
A = [int(i) for i in input().split()]
for i in range(N):
    H -= A[i]
if not (H <= 0):
    print("No")
else:
    print("Yes")
