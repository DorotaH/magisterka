n, x = list(map(int, input().split()))
a = list(map(int, input().split()))
if not n - 1 + sum(a) == x:
    print("NO")
else:
    print("YES")
