def testcase():

    n, x = list(map(int, input().split()))
    arr = list(map(int, input().split()))
    brr = list(map(int, input().split()))
    arr.sort()
    brr.sort(reverse=True)
    for i in range(n):
        if brr[i] + arr[i] > x:
            print('No')
            return
    print('Yes')
    return


import os
import sys

if os.path.exists('input.txt'):
    sys.stdin = open('input.txt')
sys.setrecursionlimit(10 ** 5)
t = int(input())
for _ in range(t - 1):
    testcase()
    input()
testcase()
