H, N = list(map(int, input().split()))
A = list(map(int, input().split()))
a_sum = sum(A, 0)

if not sum(A) - H >= 0:
    print("No")
else:
    print("Yes")
