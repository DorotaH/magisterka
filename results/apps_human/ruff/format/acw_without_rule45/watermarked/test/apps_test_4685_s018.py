l = [int(x) for x in input().split()]
k = int(input())
m = max(l)
l.remove(max(l))
for _ in range(k):
    m *= 2
print(sum(l) + m)
