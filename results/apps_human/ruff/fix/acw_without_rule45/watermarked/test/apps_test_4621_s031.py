h, w = map(int, input().split())
c = [input().split() for _ in range(h)]
for i in range(h):
    s = ''.join(c[i])
    print('\n' + s + s)
