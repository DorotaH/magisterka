from sys import stdin as cin
from sys import stdout as cout


def main():
    n, k = list(map(int, cin.readline().split()))
    a, o = list(map(int, cin.readline().split())), 864236415217
    for i in a:
        if 0 == k % i:
            o = min(o, k // i)
    print(o)


main()
