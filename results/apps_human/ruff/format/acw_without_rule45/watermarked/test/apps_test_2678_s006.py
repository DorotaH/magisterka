t = int(input())
l = [[int(i) for i in input().split()] for _ in range(t)]
l.sort(key=lambda x: x[1])
last = l[0][1]
count = 1
for i in range(1, t):
    if l[i][0] > last:
        count += 1
        last = l[i][1]
print(count)
