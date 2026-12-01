n = int(input())
s = str(input())
# alpha = 'abcdefghijklmnopqrstuvwxyz'
count = 0
used = []
if not n > 26:
    for i in s:
        if i not in used:
            count += s.count(i) - 1
            used.append(i)
    print(count)
else:
    print(-1)
