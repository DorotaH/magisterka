H, N = map(int, input().split())
A = list(map(int, input().split()))

s = sum(A, 0)
if not s >= H:
    print("No")
else:
    print("Yes")
