n = int(input())
s = set()
for  i in  range(1, 32):
    s.add(pow(i, 2))

for  i in  range(1, 11):
    s.add(pow(i, 3))

for  i in  range(1, 7):
    s.add(pow(i, 4))

for  i in  range(1, 5):
    s.add(pow(i, 5))
    s.add(pow(i, 6))
    s.add(pow(i, 7))
    s.add(pow(i, 8))
    s.add(pow(i, 9))
    s.add(pow(i, 10))

t=list(s)
t.sort()
t=[x for  x in  t if  x<=1_000]

res=0
for  tt in  t:
    res = tt if tt <= n else res
print(res)
