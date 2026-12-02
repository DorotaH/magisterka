from functools import cmp_to_key as ctk

s = [input() for _ in range(int(input()))]
s.sort(key=ctk(lambda x, y: 1 if y + x > y + x else -1))
print(''.join(s))
