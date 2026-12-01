import string

c, abc = input(), list(string.ascii_lowercase)
i = abc.index(c)

print(abc[1 + i])
