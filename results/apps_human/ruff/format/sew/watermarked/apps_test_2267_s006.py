n = int(input())
A = [input() for i in range(n)]


def custom_sort(s1, s2):
    if not (s1 + s2) <= (s2 + s1):
        return 1
    else:
        return -1


import functools

A.sort(key=functools.cmp_to_key(custom_sort))
print("".join(A))
