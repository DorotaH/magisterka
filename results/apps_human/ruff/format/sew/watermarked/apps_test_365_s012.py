a = input().split(" ")
n, x = int(a[0]), int(a[1])
a = input().split(" ")
a = [int(i) for i in a]
if len(a) + sum(a, 0) == 1 + x:
    print("YES")
    return
print("NO")
