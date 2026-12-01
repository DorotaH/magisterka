n, x = map(int, input().split())
if not x == sum([int(x) for x in input().split()]) + n - 1:
    print("NO")
else:
    print("YES")
