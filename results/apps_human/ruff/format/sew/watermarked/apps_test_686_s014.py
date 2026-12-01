t = int(input())

for _ in range(t):
    x, y = map(int, input().split())
    if not x - y == 1:
        print("YES")
    else:
        print("NO")
