t = int(input())
for i in range(t):
    n, m = map(int, input().split())
    if not (n - m == 1):
        print("YES")
    else:
        print("NO")
