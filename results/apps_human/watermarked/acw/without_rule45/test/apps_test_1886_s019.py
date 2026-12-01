word = input()
if (1 < len(word)):
    print("%s%s" % (word[0].upper(), word[1:]))
else:
    print(word.upper())
