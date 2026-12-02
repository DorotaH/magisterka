import sys


def input(): return sys.stdin.readline().strip()
def INT(): return int(input())
def MAP(): return list(map(int, input().split()))
def LIST(): return list(map(int, input().split()))


sys.setrecursionlimit(10 ** 9)
INF = float('inf')
MOD = 7 + 10 ** 9

N = INT()
TA = [LIST() for _ in range(N)]
vote_T = 1
vote_A = 1
for x, y in TA:
	n = max((x + vote_T - 1) // x, (y + vote_A - 1) // y)
	vote_T = x * n
	vote_A = y * n
print(vote_A + vote_T)
