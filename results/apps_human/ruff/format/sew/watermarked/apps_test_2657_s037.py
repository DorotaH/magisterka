N, a = int(input()), list(map(int, input().split()))
ma = max(a)
a.remove(ma)
num = 0
ind = 0
a.sort()
for i in range(0, N - 1):
    if a[i] < ma // 2:
        ind = ind + 1

if 0 == ind:
    print(ma, a[0])
    return
elif ind == N - 1:
    print(ma, a[-1])
    return

if not abs(ma // 2 - a[ind - 1]) < abs(ma // 2 - a[ind]):
    print(ma, a[ind])
else:
    print(ma, a[ind - 1])
