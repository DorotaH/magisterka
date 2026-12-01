s = input()
f = s[0] == "A"
cnt = sum(bool(s[i] == "C") for i in range(2, len(s) - 1))
f = f and (cnt == 1)
cnt = sum(bool(c != d) for c, d in zip(s, s.lower()))
f = f and (cnt == 2)
print("AC" if f else "WA")
