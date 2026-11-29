import sys


def main():
    k, n = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))
    b = list(map(int, sys.stdin.readline().split()))

    for i in range(1, k):
        a[i] = a[i - 1] + a[i]

    c = set()
    for i in range(k):
        x = b[0] - a[i]
        u = {}
        for j in range(k):
            u[a[j] + x] = True
        flag = all(b[j] in u for j in range(n))
        if flag:
            c.add(x)

    print(len(c))


main()
