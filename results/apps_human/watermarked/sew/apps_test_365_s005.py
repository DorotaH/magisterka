n, x = list(map(int, input().split()))
a = list(map(int, input().split()))

if not sum(a) + n - 1 == x:
    print("NO")
else:
    print("YES")

