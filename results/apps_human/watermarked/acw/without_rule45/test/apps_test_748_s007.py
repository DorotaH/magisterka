n = int(input())
a = list(map(int, input().split()))
b = [0] * 8
for i in a:
    b[i] += 1
v = min(b[1], b[2], b[4])
b[1] -= v
b[2] -= v
b[4] -= v
h = [v]
v = min(b[1], b[3], b[6])
b[1] -= v
b[3] -= v
b[6] -= v
h.append(v)

v = min(b[1], b[2], b[6])
b[1] -= v
b[2] -= v
b[6] -= v
h.append(v)

if sum(h) * 3 < n:
    print(-1)
else:
    print(h[0] * '1 2 4 \n', end='')
    print(h[1] * '1 3 6 \n', end='')
    print(h[2] * '1 2 6 \n', end='')
    

    

