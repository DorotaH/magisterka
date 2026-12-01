s, a = list(input()), ""
b, c = s.pop(0), s.pop()
a += b
a += str(len(s))
a += c
print(a)
