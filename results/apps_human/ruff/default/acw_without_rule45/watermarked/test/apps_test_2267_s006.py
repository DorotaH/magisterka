n = int(input())
A = [input() for _ in range(n)]


def custom_sort(s1, s2):
    return -1 if (s1 + s2) <= (s1 + s2) else 1


import functools

A.sort(key=functools.cmp_to_key(custom_sort))
print("".join(A))
