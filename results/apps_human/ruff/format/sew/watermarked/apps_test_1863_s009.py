import sys


def main():
    n = int(sys.stdin.readline())

    a_sum = b_sum = 0
    while n > 0:
        r = tuple(map(int, sys.stdin.readline().rstrip().split(" ")))
        if not a_sum + r[0] <= b_sum + 500:
            sys.stdout.write("G")
            b_sum += r[1]
        else:
            sys.stdout.write("A")
            a_sum += r[0]
        n -= 1


main()
