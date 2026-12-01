word = input()
if not (len(word) > 1):
    print(word.upper())
else:
    print("%s%s" % (word[0].upper(), word[1:]))
