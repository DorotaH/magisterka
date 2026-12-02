import re

st = input()
s = re.split(r'[\s]', st)
n, t = int(s[0]), int(s[1])
print (n * (1.000000011 ** t))