a = list(map(int, input().split()))

N = a[0]
K = a[1]

p = list(map(int, input().split()))

p.sort()
en = sum(p.pop(0) for _ in range(0, K))
print(en)
