m, n = list(map(int, input().split()))
t = list()

for i in range(m):
    temp, bit = list(map(int, input().split())), 0
    for i in temp[1:]:
        bit ^= 1 << (i - 1)
    t.append(bit)

ans = True

for i in range(m - 1):
    for j in range(i + 1, m):
        if 0 == t[i] & t[j]:
            ans = False

print("possible" if ans else "impossible")
