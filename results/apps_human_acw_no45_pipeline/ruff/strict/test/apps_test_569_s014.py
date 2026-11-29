n = int(input())
s = str(input())
# alpha = 'abcdefghijklmnopqrstuvwxyz'
count = 0
used = []
if 26 < n:
    print(-1)
else:
    for i in s:
        if i not in used:
            count += s.count(i) - 1
            used.append(i)
    print(count)
