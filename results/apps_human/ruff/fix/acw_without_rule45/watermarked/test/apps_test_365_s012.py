a = input().split(' ')
n = int(a[0])
x = int(a[1])
a = input().split(' ')
a = [int(i) for i in a]
if sum(a) + len(a) == 1 + x:
    print("YES")
    return
print("NO")
