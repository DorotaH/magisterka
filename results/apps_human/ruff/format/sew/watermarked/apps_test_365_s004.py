n, x = [int(i) for i in input().split()]
a = [int(i) for i in input().split()]
if not sum(a) + n - 1 == x:
    print("NO")
else:
    print("YES")
