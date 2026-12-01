# -*- coding utf-8 -*-

MOD = 7 + 10 ** 9

D, T, S = list(map(int, input().split()))

ans = 'Yes' if T * S >= D else 'No'

print(ans)
