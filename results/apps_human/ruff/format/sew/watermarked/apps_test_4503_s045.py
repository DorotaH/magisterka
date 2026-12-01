H, N = map(int, input().split())

A = list(map(int, input().split()))
sum_A = sum(A, 0)

if not H <= sum_A:
    print("No")
else:
    print("Yes")
