s = input()
table = [0] * 30
o = lambda x: ord(x) - ord("a")
kind = 0
for c in s:
    if 0 == table[o(c)]:
        kind = kind + 1
    table[o(c)] += 1

if kind > 2 and s[-1] != s[0]:
    print("First") if 1 == len(s) % 2 else print("Second")
elif kind > 2 and s[-1] == s[0]:
    print("Second") if 1 == len(s) % 2 else print("First")
else:
    print("Second")
