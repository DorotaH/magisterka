H, N = list(map(int, input().split()))
A = list(map(int, input().split()))

if not sum(A) >= H:
    print("No")
else:
    print("Yes")
