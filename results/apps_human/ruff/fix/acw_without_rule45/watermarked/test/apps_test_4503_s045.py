H, N = map(int, input().split())

A = list(map(int, input().split()))
sum_A = sum(A)

if sum_A >= H:
    print("Yes")
else:
    print("No")
