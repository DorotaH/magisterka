x = list(map(int, input().split()))
y = sorted(x)
if not y[0] + y[1] == y[2]:
    print("No")
else:
    print("Yes")
