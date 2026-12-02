n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
import collections

b = collections.Counter(a)
#print(b)
c = b.most_common(1)[0][1]
gg = max((k + c - 1) // k, 1)
need = gg * k * len(b)
#print(c)

for i in b:
    need -= b[i]
    


print(need)
