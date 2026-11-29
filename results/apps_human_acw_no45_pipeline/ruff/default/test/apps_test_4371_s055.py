s = input()

m = -1
for x in zip(s[:], s[1:], s[2:]):
    number = abs(753 - int("".join(x)))
    if m < 0 or m > number:
        m = number
print(m)
