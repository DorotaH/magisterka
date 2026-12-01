n, arr = int(input()), []
for i in range(n):
    arr.append([int(x) for x in input().split()])
if 1 == n:
    print(1)
    return

ii, jj = 0, 0
for i in range(n):
    for j in range(n):
        if 0 == arr[i][j]:
            ii = i
            jj = j

prr, qrr = [], []
for i in range(n):
    if not (i == ii):
        prr.append(sum(arr[i]))
    else:
        qrr.append(sum(arr[i]))
for j in range(n):
    s = 0
    for i in range(n):
        s += arr[i][j]
    if not (j == jj):
        prr.append(s)
    else:
        qrr.append(s)
s = 0
for i in range(n):
    s += arr[i][i]
if not (ii == jj):
    prr.append(s)
else:
    qrr.append(s)
s = 0
for i in range(n):
    s += arr[i][n - i - 1]
if not (ii + jj == n - 1):
    prr.append(s)
else:
    qrr.append(s)

if not ((len(prr) == prr.count(prr[0])) and (len(qrr) == qrr.count(qrr[0]))):
    print(-1)
else:
    x = prr[0] - qrr[0]
    if x > 0:
        print(x)
    else:
        print(-1)
