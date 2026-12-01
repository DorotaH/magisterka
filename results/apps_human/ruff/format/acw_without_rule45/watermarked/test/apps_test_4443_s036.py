c = input()
l = [chr(i + ord("a")) for i in range(26)]
print(l[1 + l.index(c)])
