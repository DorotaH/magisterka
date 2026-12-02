H, N = map(int, input().split())
A = map(int, input().split())

if not sum(A) >= H:
    print("No")
else:
    print("Yes")