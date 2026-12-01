n = int(input())
for i in range(n):
    x, y = map(int, input().split())
    if not abs(x - y) > 1:
        print("NO")
    else:
        print("YES")
