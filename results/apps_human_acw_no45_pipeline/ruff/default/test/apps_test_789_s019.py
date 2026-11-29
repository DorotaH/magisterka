s = input()
r = 1 if s[0] == "4" else 2
for c in s[1:]:
    r = 2 * r + 1 if c == "4" else 2 * r + 2
print(r)
