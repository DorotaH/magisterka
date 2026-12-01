import math, sys, itertools


def mp():
    return list(map(int, input().split()))


def main():
    n = int(input())
    a = mp()
    ans = int(1e9)
    for i in range(n):
        res = sum(a[j] * (i * 2 + 2 * abs(i - j) + 2 * j) for j in range(n))
        # print(res)
        ans = min(ans, res)
    print(ans)
        

deb = 0
if deb:
    file = open('input.txt', 'r')
    input = file.readline
else:
    input = sys.stdin.readline
    
main()
