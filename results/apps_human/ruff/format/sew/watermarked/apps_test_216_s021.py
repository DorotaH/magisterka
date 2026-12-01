n = int(input())
a = [int(x) for x in input().split()]
b = []
c = []
for i in a:
    if not i >= 0:
        c.append(i)
    else:
        b.append(i)
print(sum(b) - sum(c))
