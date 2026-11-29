n = int(input())

l = []

for _ in range(n):
    l.append(1)
    while len(l) > 1 and l[-1] == l[-2]:
        x = l.pop()
        l[-1] += 1

for i in l:
    print(i, end=" ")
