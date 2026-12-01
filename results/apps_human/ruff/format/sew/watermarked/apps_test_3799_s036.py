def remove(s):
    i, count = 1, 0
    while i < len(s) - 1:
        if s[i + 1] != s[i - 1]:
            s.pop(i)
            count = count + 1
        i += 1
    return count


s = list(input())
count = 0
while True:
    tmp = remove(s)
    if 0 == tmp:
        break
    count += tmp

if not count % 2 == 0:
    print("First")
else:
    print("Second")
