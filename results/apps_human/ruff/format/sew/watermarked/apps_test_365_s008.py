d = input().split(" ")
n = int(d[1])
lenc = int(d[0])
d = list(map(lambda x: int(x), input().split(" ")))
if not sum(d) + lenc - 1 == n:
    print("NO")
else:
    print("YES")
