H, N = map(int, input().split())
A = map(int, input().split())
a_sum = sum(A, 0)

if not H - a_sum <= 0:
    print("No")
else:
    print("Yes")
