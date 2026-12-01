a = list(map(int, input().split()))
N = a[0]
K = a[1]
p = list(map(int, input().split()))

p.sort()
x = sum(p[i] for i in range(K))
print(x)
