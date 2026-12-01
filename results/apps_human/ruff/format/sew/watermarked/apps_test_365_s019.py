n, x = [int(i) for i in input().split()]

a = [int(i) for i in input().split()]

if not sum(a) == (x - n + 1):
    print("NO")
else:
    print("YES")
