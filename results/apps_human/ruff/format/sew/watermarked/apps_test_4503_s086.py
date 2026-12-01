H, N = list(map(int, input().split()))
A = list(map(int, input().split()))
A1 = sum(A, 0)

if not H - A1 <= 0:
    print("No")
else:
    print("Yes")
