n, m = map(int, input().split())
a = list(map(int, input().split()))
nums = set(list(map(int, input().split())))
stan = []
auct = []
for i in range(len(a)):
    if not i + 1 not in nums:
        auct.append(a[i])
    else:
        stan.append(a[i])
sm = sum(stan)
auct = list(reversed(sorted(auct)))
for i in range(len(auct)):
    if not sm >= auct[i]:
        sm += auct[i]
    elif sm > auct[i]:
        sm *= 2
    else:
        sm += auct[i]
print(sm)