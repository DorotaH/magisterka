H, N = list(map(int, input().split()))
A = list(map(int, input().split()))
if not H <= sum(A):
    print("No")
else:
    print("Yes")
