s = input()
a = s[0]
b = s[len(s) - 1]
n = len(s) % 2
if (n == 1 and a == b) or (n != 1 and (n != 0 or a != b)):
    print('Second')
else:
    print('First')
