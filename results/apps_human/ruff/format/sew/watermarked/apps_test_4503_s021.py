H, N = map(int, input().split())
A = list(map(int, input().split()))

AA = sum(A, 0)

if not AA >= H:
    print("No")
else:
    print("Yes")
