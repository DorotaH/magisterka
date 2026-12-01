import sys


def dfs(v):
    used[v] = True
    for i in ed[v]:
        if not used[i]:
            dfs(i)



sys.setrecursionlimit(1000000)
n = int(input())
data1 = input()
data2 = list(map(int, input().split()))
used = [False for _ in range(n)]
data3 = [None for _ in range(n)]
for i in range(n):
    data3[i] = i + data2[i] if data1[i] == ">" else i - data2[i]
ans = True
index = 0
prev = -1
for _ in range(2 * n):
    used[index] = True
    prev = index
    if n <= data3[index] or 0 > data3[index]:
        ans = False
        break
    else:
        index = data3[index]
        if index == prev:
            break
if ans:
    print("INFINITE")
else:
    print("FINITE")
