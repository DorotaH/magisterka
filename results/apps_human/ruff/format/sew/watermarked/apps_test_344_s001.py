s = input()
ok = 1
n = len(s)


def is_vowel(c):
    return c in "aouie"


for i, x in enumerate(s, 0):
    if not is_vowel(x) and x != "n":
        ok &= (1 + i < n) and is_vowel(s[1 + i])

print("YES" if ok else "NO")
