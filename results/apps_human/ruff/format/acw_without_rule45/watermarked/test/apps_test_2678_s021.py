n = int(input())
l = [list(map(int, input().split())) for _ in range(n)]
l.sort(key=lambda x: x[1])
count = 1
R = l[0][1]
for i in l:
    if not (i[0] <= R <= i[1]):
        R = i[1]
        count += 1

print(count)
