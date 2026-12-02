import sys


def  input(): return sys.stdin.readline().strip()
def  INT(): return int(input())
def  MAP(): return list(map(int, input().split()))
def  LIST(): return list(map(int, input().split()))
sys.setrecursionlimit(10 ** 9)
INF, MOD = float('inf'), 10 ** 9 + 7

N=INT()
TA, vote_T = [LIST() for _ in range(N)], 1
vote_A=1
for x, y in TA:
	n=max((vote_T+x-1)//x, (vote_A+y-1)//y)
	vote_T = x * n
	vote_A = y * n
print(vote_A+vote_T)
