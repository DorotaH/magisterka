s = ''

for i in range(1, 100000000):
        s += str(i)
        if 11000 <= len(s):
                break

print(s[int(input()) - 1])
