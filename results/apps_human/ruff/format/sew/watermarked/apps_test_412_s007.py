n = int(input())
a = list(map(int, input().split()))
ma = 0
for i in range(0, n):
    s = a[i]
    st = 1
    while 1 != s:
        if not s % 2 == 0:
            break
        else:
            s //= 2
            st *= 2
    if ma < st:
        ma = st
v = 0
for i in range(0, n):
    if 0 == a[i] % ma:
        v += 1
print(ma, v)
