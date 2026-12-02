import sys


def  input(): return sys.stdin.readline().strip()
def  INT(): return int(input())
def  MAP(): return list(map(int, input().split()))
def  LIST(): return list(map(int, input().split()))
sys.setrecursionlimit(10 ** 9)
INF, mod = float('inf'), 10 ** 9 + 7

N, P = INT(), LIST()

P.append(-1)

ans = 0
i = 0

while  i < N:
    if P[i]==1+i:
        ans = ans + 1
        if  P[i+1]==i+2:
            i = i + 1
    i = i + 1

print(ans)
