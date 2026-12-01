import sys


def main():
    s, v1, v2, t1, t2 = list(map(int, sys.stdin.readline().split()))
    a1 = 2 * t1 + v1 * s
    a2 = 2 * t2 + v2 * s
    if a1 < a2:
        print("First")
    elif a1 > a2:
        print("Second")
    else:
        print("Friendship")


main()
