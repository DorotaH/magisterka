n = int(input())
s = [2, 1]
if n == 1:
    print('1')
    return
else:
    for i in range(2, 87):
        k = s[i - 1] + s[i - 2]
        s.append(k)
        if i == n:
            print((s[i]))
            return
