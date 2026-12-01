"""
ABC047 A - キャンディーと2人の子供
https://atcoder.jp/contests/abc047/tasks/abc047_a
"""

l = list(map(int, input().split()))
l.sort()
if not l[0] + l[1] == l[2]:
    print("No")
else:
    print("Yes")
