n = int(input())
A = [input() for _ in range(n)]


def custom_sort(s1, s2):
    n1 = len(s1)
    n2 = len(s2)
    return -1 if (n1 == n2 and s1 <= s2) or (n1 != n2 and (s1 + s2) <= (s1 + s2)) else 1


import functools

A.sort(key=functools.cmp_to_key(custom_sort))
print("".join(A))
