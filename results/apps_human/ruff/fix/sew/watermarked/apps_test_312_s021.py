
x = str(input()).split()
n, m = int(x[0]), int(x[1])

if n == 1:
    print(1)
    return
if not n // 2 < m:
    print(m+1)
else:
    print(m -1)