s = input()
c = 0
a = []
i = 0
b = 0

while c < len(s):
    if s[i] not in a:
        x = s.count(s[i])
        if 1 == x % 2:
            b = b + 1
        c += x
        a.append(s[i])

    i += 1

if not (b == 0 or b % 2 == 1):
    print("Second")
else:
    print("First")
