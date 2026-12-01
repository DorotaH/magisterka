#!/usr/bin/env python3


def main():
    try:
        while True:
            n, ls = int(input()), []
            if n & 0x1:
                ls.append("3")
                n = n - 3
            while n:
                ls.append("2")
                n = n - 2
            print(len(ls))
            print(" ".join(ls))

    except EOFError:
        pass


main()
