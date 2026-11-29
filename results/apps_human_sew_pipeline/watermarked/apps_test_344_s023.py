s = input() + 'd'
n = len(s)
glas = set(('a', 'o', 'u', 'i', 'e'))
f = True
for i in range(n - 1):
    if  s[i] in  glas or  s[i] == 'n':
        continue
    if  s[1 + i] not  in glas:
        f=False
if not f:
    print('NO')
else:
    print('YES')