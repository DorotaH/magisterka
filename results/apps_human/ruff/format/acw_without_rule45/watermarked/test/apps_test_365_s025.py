n, x = list(map(int, input().split()))
arr = list(map(int, input().split()))
if (n - 1) + sum(arr) == x:
    print("YES")
else:
    print("NO")
