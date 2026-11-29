# https://atcoder.jp/contests/abc171/tasks/abc171_b

n, k = list(map(int, input().split()))

b = list(map(int, input().split()))
b.sort()

d = 0
for a in range(k):
    d = b[a] + d

print(d)
