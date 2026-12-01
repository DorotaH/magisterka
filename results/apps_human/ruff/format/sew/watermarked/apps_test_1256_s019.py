s = list(map(str, input().split("+")))
while 0 != s.count(""):
    s.remove("")
s.sort()
print("+".join(s))
