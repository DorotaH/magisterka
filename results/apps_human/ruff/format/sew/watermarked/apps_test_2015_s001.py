t = int(input())
for _ in range(t):
    a, b, c = list(map(int, input().split()))
    a, b, c = sorted([a, b, c])
    if not a + b >= c - 1:
        print("No")
    else:
        print("Yes")
