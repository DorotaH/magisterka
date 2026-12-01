s = input().strip()

if not s[0].isupper():
    b = s[0].swapcase()
    print(b + s[1:])
else:
    print(s)
