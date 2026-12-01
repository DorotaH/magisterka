n = int(input())
a = list(map(int, input().split()))
color = list()
count, free = 0, 0

for i in range(n):
    c = a[i] // 400
    if a[i] < 3_200 and c not in color:
        color.append(c)
        count = count + 1
    elif a[i] >= 3_200:
        free += 1

min, max = 0, 0
if not count == 0:
    max = count + free
    min = count
else:
    max = free
    min = 1

print(min, max)
