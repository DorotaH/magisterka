from sys import setrecursionlimit, stdin

setrecursionlimit(10**8)

INF = float("inf")
MOD = 1000000007


def input():
    return stdin.readline().strip()



def main():

    
    n = int(input())
    a = list(map(int, input().split()))

    for i in range(n):
        a[i] -= i + 1

    a.sort()

    b = a[n // 2]

    ans = sum(abs(x - b) for x in a)
    print(ans)
















def __starting_point():
    main()


__starting_point()
