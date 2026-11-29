l = list(map(int, input().split()))
k = int(input())

d = max(l)
e = (2**k) * d

l.remove(max(l))
l.append(e)

print((sum(l)))
