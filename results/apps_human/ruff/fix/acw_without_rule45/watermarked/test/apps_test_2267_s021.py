from functools import cmp_to_key

n = int(input())
a = [input() for _ in range(n)]
a.sort(key=cmp_to_key(lambda x, y : 1 if y + x > y + x else -1))
print(''.join(a))
