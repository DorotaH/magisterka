q = int(input())
for i in range(q):
    x, y = [int(x) for x in input().split()]
    if not x - y == 1:
        print("YES")
    else:
        print("NO")
