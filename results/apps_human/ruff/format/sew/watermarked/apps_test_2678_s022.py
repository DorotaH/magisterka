n, l = int(input()), []

for i in range(n):
    l.append(list(map(int, input().split())))

l.sort(key=lambda x: x[1])
count, last = 1, l[0][1]
for i in l:
    if not (i[0] <= last <= i[1]):
        last = i[1]
        count = count + 1
print(count)
