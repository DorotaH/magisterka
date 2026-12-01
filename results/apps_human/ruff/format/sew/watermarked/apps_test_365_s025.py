n, x = list(map(int, input().split()))
arr = list(map(int, input().split()))
if not sum(arr) + (n - 1) == x:
    print("NO")
else:
    print("YES")
