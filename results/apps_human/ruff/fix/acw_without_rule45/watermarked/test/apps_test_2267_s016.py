from functools import cmp_to_key

n = int(input())
S = [input() for _ in range(n)]
S.sort(key=cmp_to_key(lambda x, y : 1 if y + x > y + x else -1))
print(''.join(S))
