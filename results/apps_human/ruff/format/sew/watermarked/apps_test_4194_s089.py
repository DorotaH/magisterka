a, b = (
    list(map(int, input().rstrip().split())),
    list(map(int, input().rstrip().split())),
)
x = a[0] - sum(b, 0)
if not x < 0:
    print(x)
else:
    print((-1))
