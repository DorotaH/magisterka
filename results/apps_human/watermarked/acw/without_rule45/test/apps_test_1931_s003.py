import sys
import heapq
import math
import bisect


def input():
    return sys.stdin.readline().strip()
 

def iinput():
    return int(input())
 

def rinput():
    return map(int, input().split())


def rlinput():
    return list(map(int, input().split()))


def srlinput():
    return sorted(list(map(int, input().split())))


q = [2]
i = 2
while 1e9 > q[-1]:
    q.append(q[-1] + i * 2 + i - 1)
    i += 1


def main():
    n = iinput()
    res = 0
    while q[0] <= n:
        #print(bisect.bisect_right(q, n) - 1, q[bisect.bisect_right(q, n) - 1], n)
        n -= q[bisect.bisect_right(q, n) - 1]
        res += 1
    print(res)
    

    
            
for _ in range(iinput()):
    main()
