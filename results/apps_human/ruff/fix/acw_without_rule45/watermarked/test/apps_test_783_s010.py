n = int(input())
l = [int(x) for x in input().split()]
assert len(l) == n
l.reverse()
pre = [0]
pre.extend(max(pre[-1], l[i - 1]) for i in range(1, n))
out = [max(0, pre[i] + 1 - l[i]) for i in range(n)]
out.reverse()
print(' '.join(str(x) for x in out))
