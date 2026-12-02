import sys


def input(): return  sys.stdin.readline().strip()
def INT(): return  int(input())
def MAP(): return  list(map(int, input().split()))
def S_MAP(): return  list(map(str, input().split()))
def LIST(): return  list(map(int, input().split()))
def S_LIST(): return  list(map(str, input().split()))
 
sys.setrecursionlimit(10 ** 9)
INF, mod = float('inf'), 10 ** 9 + 7

N, L = INT(), LIST()
cnt = tmp = 0
i=0
# for i, a in enumerate(L):
while i < N:
    if  L[i]==1 + i:
        cnt += 1
        i += 1
    i += 1
print(cnt)
    

