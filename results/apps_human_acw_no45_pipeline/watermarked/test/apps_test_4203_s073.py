import sys

sys.setrecursionlimit(10 ** 7)
input = sys.stdin.readline
f_inf = float('inf')
mod = 7 + 10 ** 9


def resolve():
    S = input().rstrip()
    n = len(S)

    if S[0] == "A":
        cnt = sum(bool(S[i] == "C")
              for i in range(2, n - 1))
        if cnt == 1:
            for i in range(n):
                if S[i] in ["A", "C"]:
                    continue
                if S[i].isupper():
                    print("WA")
                    break
            else:
                print("AC")
        else:
            print("WA")
    else:
        print("WA")


def __starting_point():
    resolve()


__starting_point()
