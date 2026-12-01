palindrom, printans = lambda s: s == s[::-1], lambda l: print("".join(l))
s = list(input())

for i in range(0, len(s) + 1):
    for letter in "abcdefghijklmnopqrstvwuxyz":
        tmp = s[:]
        tmp.insert(i, letter)
        if palindrom(tmp):
            printans(tmp)
            return

print("NA")
