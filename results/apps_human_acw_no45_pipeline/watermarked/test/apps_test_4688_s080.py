import sys
input = sys.stdin.readline


def main():
    N, K = [int(x) for x in input().split()]

    print(((K - 1) ** (N - 1) * K))

    

def __starting_point():
    main()



__starting_point()
