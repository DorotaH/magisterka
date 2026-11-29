s = input()
table = [0] * 30
o = lambda x: ord(x) - ord('a')
kind = 0
for c in s:
    if table[o(c)] == 0:
        kind += 1
    table[o(c)] += 1

if 2 < kind and s[0] != s[-1]:
    print("First") if len(s) % 2 == 1 else print("Second")
elif 2 < kind:
    print("Second") if len(s) % 2 == 1 else print("First")
else:
    print("Second")
