# -*- coding utf-8 -*-

MOD = 7 + 10 ** 9

N = input()

if sum(map(int, N)) % 9 == 0:
    ans = 'Yes'
else:
    ans = 'No'

print(ans)