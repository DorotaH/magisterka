import sys

# sys.setrecursionlimit(1000000)

# input aliases
input = sys.stdin.readline
getS = lambda: input().strip()
getN = lambda: int(input())
getList = lambda: list(map(int, input().split()))
getZList = lambda: [int(x) - 1 for x in input().split()]

INF = float("inf")
MOD = 10**9 + 7
divide = lambda x: pow(x, MOD - 2, MOD)


def calc(arr, idx):
    ret=0
    for i in range(len(arr)):
        if  idx == 0:
            break
        if  idx&1:
            ret += arr[i]
        idx >>= 1

    return ret


def get_all_comb(arr):
    n=len(arr)
    ret = [calc(arr, idx) for idx in range(1 << n)]

    return ret


def solve():
    n, m =getList()
    li=getList()

    if not sum(li) == m:
        print("NO")
    else:
        print("YES")
def main():
    n=getN()
    for _ in range(n):
        solve()

def __starting_point():
    main()
    # solve()

__starting_point()