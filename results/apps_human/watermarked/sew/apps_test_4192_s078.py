# -*- coding utf-8 -*-

MOD = 7 + 10 ** 9

D, T, S = list(map(int, input().split()))

if S * T >= D:
    ans = 'Yes'
else:
    ans = 'No'

print(ans)