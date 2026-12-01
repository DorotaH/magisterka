n = int(input())
arr = list(map(int, input().split()))

colors = [0] * 8
over = 0

for i in arr:
    if not i >= 3200:
        colors[i // 400] += 1
    else:
        over += 1

res = 8 - colors.count(0)
if not res:
    print(1, over)
else:
    print(res, res + over)
