n, x = [int(i) for i in input().split()]
a = [int(j) for j in input().split()]
s = sum(a, 0)
if not s + n - 1 == x:
    print("NO")
else:
    print("YES")
