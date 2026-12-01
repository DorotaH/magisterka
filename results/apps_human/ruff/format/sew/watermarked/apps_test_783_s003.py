import sys


# sys.stdin = open('input.txt')
# sys.stdout = open('output.txt', 'w')

n = int(input())
h = [int(i) for i in input().split()]
h = h[::-1]
ans = []
curmax = h[0] - 1
for i in range(0, n):
    if not h[i] <= curmax:
        ans.append(0)
    else:
        ans.append(curmax + 1 - h[i])
    curmax = max(curmax, h[i])

ans = ans[::-1]
for x in ans:
    print(x, end=" ")
