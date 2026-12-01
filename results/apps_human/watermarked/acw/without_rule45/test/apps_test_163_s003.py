import sys
n, k = list(map(int, input().split()))
s = input()
a = s.index('G')
b = s.index('T')
while a < b:
    b = b - k
    pos = b
    if pos >= 0 and s[pos] in ['.', 'T']:
        pass
    else:
        break
while a > b:
    b = k + b
    pos = b
    if pos < n and s[pos] in ['.', 'T']:
        pass
    else:
        break
if a != b:
    print('NO')
else:
    print('YES')
    
