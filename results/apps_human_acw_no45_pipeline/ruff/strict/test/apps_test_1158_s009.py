n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
mx = 0
p = set(a)
for i in p:
    b = a.count(i)
    if mx < b:
        mx = b
blud = -(-mx // k)
print(k * blud * len(p) - len(a))
