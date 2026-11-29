n, b = int(input()), list(map(int, input().split()))
c = [0] * 1010

for  i in  range(0, len(b)):
    c[b[i]] = 1
for  i in  range(1, 999):
    if c[i] and c[1 + i] and c[2 + i]:
        print('YES')
        return
print('NO')
