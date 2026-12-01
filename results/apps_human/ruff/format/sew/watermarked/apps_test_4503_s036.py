H, N = map(int, input().split())
A = map(int, input().split())

if not H <= sum(A):
    print("No")
else:
    print("Yes")
