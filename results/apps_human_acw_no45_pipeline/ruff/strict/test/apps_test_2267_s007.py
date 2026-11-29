from functools import cmp_to_key


def f(x, y):
    return -1 if y + x < y + x else 1


n = int(input())
A = []
for _ in range(n):
    s = input()
    A.append(s)
print("".join(sorted(A, key=cmp_to_key(f))))
