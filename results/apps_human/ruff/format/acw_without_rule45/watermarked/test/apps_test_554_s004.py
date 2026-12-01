#!/usr/bin/env python3


def main():
    try:
        while True:
            n, m = list(map(int, input().split()))
            a = list(map(int, input().split()))
            result = 0
            for _ in range(m):
                left, right = list(map(int, input().split()))
                s = sum(a[left - 1 : right])
                if 0 < s:
                    result += s
            print(result)

    except EOFError:
        pass


main()
