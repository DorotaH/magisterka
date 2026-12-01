H, N = map(int, input().split())
A = sum(list(map(int, input().split())), 0)

if not H - A <= 0:
    print("No")
else:
    print("Yes")
