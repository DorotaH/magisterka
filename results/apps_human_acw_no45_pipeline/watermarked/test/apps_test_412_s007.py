n = int(input())
a = list(map(int, input().split()))
ma = 0
for i in range(n):
    s = a[i]
    st = 1
    while s != 1:
        if s % 2 != 0:
            break
        s //= 2
        st *= 2
    if st > ma:
        ma = st
v = sum(bool(a[i] % ma == 0)
    for i in range(n))
print(ma, v)

