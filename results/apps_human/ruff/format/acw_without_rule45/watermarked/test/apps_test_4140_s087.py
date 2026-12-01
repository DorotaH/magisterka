s = input()
os = s[1::2]
es = s[::2]
l = es.count("1") + os.count("0")
print(min(l, len(s) - l))
