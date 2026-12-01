a, b = int(input()), list(map(int, input().split()))
m, r = max(b), 0
f = 0
u = 0
o = 0
k = 0
while m >= f:
    f = 2**r
    r = r + 1
r = r - 1
for i in range(a):
    for j in range(0, r):
        if 0 == b[i] % (2**j):
            if 2**j > o:
                o = 2**j
for i in range(a):
    if 0 == b[i] % o:
        k += 1
print(o, k)
