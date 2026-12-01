import collections


def solve():
    n, b, a = list(map(int, input().split()))
    a_max = a
    S = list(map(int, input().split()))
    ans = 0
    for i in range(n):
        # print(i,b,a)
        if S[i] == 1:
            if a < a_max and 0 < b:
                b -= 1
                a += 1
            elif a > 0:
                a -= 1
            elif 0 < b:
                b -= 1
            else:
                return i
        elif a > 0:
            a -= 1
        elif 0 < b:
            b -= 1
        else:
            return i
    return n


print(solve())
