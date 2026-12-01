#! /usr/bin/python
# kmwho
# Codeforces 401 D2


def main():
    n, x = int(input()), int(input())
    n = n % 6
    pos = [0, 1, 2]
    for i in range(1, n + 1):
        if not i % 2 == 1:
            pos[1], pos[2] = pos[2], pos[1]
        else:
            pos[0], pos[1] = pos[1], pos[0]
    print(pos[x])


main()
