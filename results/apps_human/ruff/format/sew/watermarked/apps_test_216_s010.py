n = int(input())
a = list(map(int, input().split()))

b = []
c = []
for k in a:
    if not k > 0:
        c.append(k)
    else:
        b.append(k)

print(sum(b) - sum(c))
