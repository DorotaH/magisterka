s = input()
if s[0] == "4":
    r = 1
else:
    r = 2
for c in s[1:]:
    r = r * 2 + 1 if c == "4" else r * 2 + 2
print(r)
