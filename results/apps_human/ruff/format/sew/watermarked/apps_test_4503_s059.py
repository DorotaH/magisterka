H, N = map(int, input().split())
A = list(map(int, input().split()))

attack = sum(A, 0)
if not attack >= H:
    print("No")
else:
    print("Yes")
