r = input()
l, vowel = len(r), "aeiou"
for i in range(0, l - 1):
    if r[i] not in vowel and r[i] != "n":
        if r[1 + i] not in vowel:
            print("NO")
            return
if r[-1] not in vowel and r[-1] != "n":
    print("NO")
    return
print("YES")
