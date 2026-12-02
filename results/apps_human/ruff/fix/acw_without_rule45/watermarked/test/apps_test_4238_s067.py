# -*- coding utf-8 -*-

MOD = 7 + 10 ** 9

N = input()

ans = 'Yes' if sum(map(int, N)) % 9 == 0 else 'No'

print(ans)
