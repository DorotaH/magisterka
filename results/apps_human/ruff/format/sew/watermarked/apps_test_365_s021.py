line = list(map(int, input().split()))
n, x = line
encoding = list(map(int, input().split()))
if not sum(encoding) + n - 1 == x:
    print("NO")
else:
    print("YES")
