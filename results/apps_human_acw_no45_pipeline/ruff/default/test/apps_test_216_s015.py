n = int(input())
a = list(map(int, input().split()))
b = [i for i in a if i > 0]
c = [i for i in a if i <= 0]
sb = 0
sc = 0
if b:
    sb = sum(b)
if c:
    sc = sum(c)
print(sb - sc)
