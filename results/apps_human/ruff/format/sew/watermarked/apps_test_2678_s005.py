t, l = int(input()), []
for i in range(t):
    l.append([int(i) for i in input().split()])
l.sort(key=lambda x: x[1])
last, count = l[0][1], 1
for i in range(1, t):
    if l[i][0] > last:
        count = count + 1
        last = l[i][1]
print(count)
