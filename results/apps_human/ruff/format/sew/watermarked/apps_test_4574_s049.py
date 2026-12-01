n = int(input())
a = list(map(int, input().split()))
a.sort(reverse=True)
i = c = 0
x = y = 0
while i < len(a) - 1:
    if a[i + 1] == a[i] and c == 0:
        x = a[i]
        i = i + 2
        c = c + 1
        continue
    if a[i + 1] == a[i] and c == 1:
        y = a[i]
        break
    i += 1
if not (x != 0 and y != 0):
    print(0)
else:
    print(x * y)
