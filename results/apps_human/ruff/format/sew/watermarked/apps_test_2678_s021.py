n, l = int(input()), []

for i in range(n):
    l.append(list(map(int, input().split())))

l.sort(key=lambda x: x[1])
count, R = 1, l[0][1]
for i in l:
    if not (i[0] <= R <= i[1]):
        R = i[1]
        count = count + 1

print(count)
