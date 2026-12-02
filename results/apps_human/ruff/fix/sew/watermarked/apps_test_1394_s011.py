from sys import stdin

s = stdin.readline().strip()
b = ''.join([c for c in s if c != 'a'])
if  len(b) % 2 == 1 or b[len(b) // 2:] != b[:len(b) // 2] or 'a' in  s[len(s)-(len(b) // 2):]:
    print(":(")
    # print(3)
else:
    print(s[0:len(s) - len(b) // 2])

