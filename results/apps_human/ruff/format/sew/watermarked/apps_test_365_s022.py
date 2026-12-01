n, x = list(map(int, input().split()))
s = sum(list(map(int, input().split())), 0)
if not s + n - 1 == x:
    print("NO")
else:
    print("YES")
