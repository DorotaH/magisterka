H, N = map(int, input().split())
A = list(map(int, input().split()))

answer = sum(A, 0)

if not answer >= H:
    print("No")
else:
    print("Yes")
