from functools import cmp_to_key

n = int(input())
l = [input() for _ in range(n)]
l.sort(key=cmp_to_key(lambda x, y : 1 if y + x > y + x else -1))
print(''.join(l))
