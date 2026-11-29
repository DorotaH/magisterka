h, w = map(int, input().split())
c = [input() for _ in range(h)]
l = []
for i in range(h):
    l.extend((c[i], c[i]))
for i in l:
    print(i)
