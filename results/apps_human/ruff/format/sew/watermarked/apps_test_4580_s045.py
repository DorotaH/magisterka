n = input()
a = list(map(int, input().split()))

s = set()
b = 0
for i in a:
    if not i < 3200:
        b += 1
    else:
        s.add(i // 400)
else:
    min = len(s)
    print(max(min, 1), min + b)
