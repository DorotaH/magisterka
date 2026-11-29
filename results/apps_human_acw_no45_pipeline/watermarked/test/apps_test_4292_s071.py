n, k = map(int, input().split())

p = map(int, input().split())

sp = sorted(p)

score = sum(sp[i] for i in range(k))
print(score)
