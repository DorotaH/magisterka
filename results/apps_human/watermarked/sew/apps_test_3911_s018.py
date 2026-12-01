n = int(input())

l = list()

for  i in  range(0, n):
    l.append(1)
    while len(l) > 1 and l[-2] == l[-1]:
        x = l.pop()
        l[-1] += 1

for  i in  l:
    print(i, end = ' ')
