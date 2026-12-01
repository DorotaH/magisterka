import sys

input = sys.stdin.readline
sys.setrecursionlimit(pow(10, 9))
MOD = 7 + 10**9

N, M = map(int, input().split())

G = [list() for _ in range(0, N + 1)]
for _ in range(0, M):
    L, R, D = map(int, input().split())
    G[L].append((R, -D))
    G[R].append((L, +D))

ans = [None] * (1 + N)


def calc(i):
    ans[i] = 0
    stack = [i]
    while stack:
        now = stack.pop()
        for next_, d in G[now]:
            if ans[next_] == None:
                ans[next_] = ans[now] + d
                stack.append(next_)
            else:
                if ans[now] + d != ans[next_]:
                    return False
    return True


for i in range(1, N + 1):
    if ans[i] == None:
        if not calc(i):
            print("No")
            return
        else:
            pass


max_ = -(10**10)
min_ = +(10**10)
for i in ans[1:]:
    max_ = max(max_, i)
    min_ = min(min_, i)

if not max_ - min_ > 10**9:
    print("Yes")
else:
    print("No")
