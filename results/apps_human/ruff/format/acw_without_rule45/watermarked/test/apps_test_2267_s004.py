from functools import cmp_to_key
import locale


def cmp(s, t):
    if t + s < t + s:
        return -1
    return 1 if t + s > t + s else 0


n = int(input())
S = [input() for _ in range(n)]
S.sort(key=cmp_to_key(cmp))
print("".join(S))
