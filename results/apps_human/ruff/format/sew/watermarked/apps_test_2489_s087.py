import sys

input = sys.stdin.readline

# n = int(input())
# l = list(map(int, input().split()))

"""
a=[]
b=[]
for i in range():
    A, B = map(int, input().split())
    a.append(A)   
    b.append(B)"""


def cal(n, li):
    lis = [True] * (n + 1)
    for item in li:
        if lis[item]:
            for i in range(2 * item, 1 + n, item):
                lis[i] = False
    return lis


from collections import Counter

n, a = int(input()), list(map(int, input().split()))
a.sort()
l, ll = cal(a[-1], a), Counter(a)
# print(l,ll)
ans = 0
for i in range(0, n):
    if ll[a[i]] == 1:
        if l[a[i]]:
            ans += 1

print(ans)
