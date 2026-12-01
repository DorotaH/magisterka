n, m = (
    [int(x) for x in input().strip().split()],
    [int(y) for y in input().strip().split()],
)
if not n[1] == (sum(m) + n[0] - 1):
    print("NO")
else:
    print("YES")
