n = int(input())
for i in range(n):
    x, y = map(int, input().split())
    if not x - y == 1:
        print("YES")
    else:
        print("NO")
