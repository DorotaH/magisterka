n, s = int(input()), []
s.append(2)
s.append(1)
if not n == 1:
    for i in range(2, 87):
        k = s[i - 2] + s[i - 1]
        s.append(k)
        if i == n:
            print((s[i]))
            return
else:
    print("1")
    return
