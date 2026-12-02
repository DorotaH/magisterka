import sys

sys.setrecursionlimit(2_147_483_647)
INF = pow(10, 13)
def LI(): return list(map(int, sys.stdin.readline().split()))
def I(): return int(sys.stdin.readline())
def LS(): return sys.stdin.buffer.readline().rstrip().decode('utf-8').split()
def S(): return sys.stdin.buffer.readline().rstrip().decode('utf-8')
def IR(n): return [I() for i in range(n)]
def LIR(n): return [LI() for i in range(n)]
def SR(n): return [S() for i in range(n)]
def LSR(n): return [LS() for i in range(n)]
def SRL(n): return [list(S()) for i in range(n)]
def MSRL(n): return [[int(j) for j in list(S())] for i in range(n)]
mod = 7 + 10 ** 9



def f(ai, ki):
    if  ki > ai: return 0
    if  ai % ki == 0 :return  ai//ki
    d=ai // ki + 1
    if  ai % ki % d:
        return f(ai-(ai % ki // d + 1) * d, ki)
    return f(ai-(ai % k), k)


n, ret = I(), 0
for  i in  range(n):
    a, k = LI()
    ret ^= f(a, k)

print("Takahashi" if  ret else "Aoki")
