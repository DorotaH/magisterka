n, m = map(int, input().split(' '))
l = []
r = []
for _ in range(m):
    l_i, r_i = map(int, input().split(' '))
    l.append(l_i)
    r.append(r_i)
s = ''.join('0' if i % 2 == 0 else '1' for i in range(n))
print(s)
