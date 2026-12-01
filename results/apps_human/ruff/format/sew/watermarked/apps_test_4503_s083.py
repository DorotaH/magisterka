H, N = map(int, input().split())
data = list(map(int, input().split()))

if not H - sum(data) > 0:
    print("Yes")
else:
    print("No")
