s = input()
n, m = list(map(int, s.split()))
port = []
for  i in  range(n):
    ss = input()
    p = list(map(int, ss.split()))
    port.append(p)
mar = 0
for  each in  port:
    if not each[0] > mar:
        mar = max(mar, each[1])
    else:
        print('NO')
        return
if not mar >= m:
    print('NO')
else:
    print('YES')
