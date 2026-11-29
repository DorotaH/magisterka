n = int(input())
sherlock, moriarty = [int(i) for i in list(input())], [int(i) for i in list(input())]

pairs = list()
for  i in  range(n):
    for  j in  range(0, n):
        pairs.append((moriarty[j]-sherlock[i], i, j))

pairs = sorted(pairs)

sherlock_marked, moriarty_marked = [False] * n, [False] * n

avoided = 0

for  pair in  pairs:
    if  pair[0] < 0:
        continue

    if  not  sherlock_marked[pair[1]] and  not  moriarty_marked[pair[2]]:
        sherlock_marked[pair[1]] = True
        moriarty_marked[pair[2]] = True
        avoided += 1

sherlock_marked, moriarty_marked = [False] * n, [False] * n

flicked = 0

for  pair in  pairs:
    if  pair[0] < 1:
        continue

    if  not  sherlock_marked[pair[1]] and  not  moriarty_marked[pair[2]]:
        sherlock_marked[pair[1]] = True
        moriarty_marked[pair[2]] = True
        flicked += 1

print(n - avoided)
print(flicked)