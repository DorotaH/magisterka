n = int(input())
A = [input() for i in range(n)]


def custom_sort(s1, s2):
    n1, n2 = len(s1), len(s2)
    if not n1 == n2:
        if (s1 + s2) <= (s2 + s1):
            return -1
        else:
            return 1
    else:
        if s1 <= s2:
            return -1
        else:
            return 1


import functools

A.sort(key=functools.cmp_to_key(custom_sort))
print("".join(A))
