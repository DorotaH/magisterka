s = input()
t = ""
for i in range(0, len(s)):
    if s[i] == "a" or s[i] == "b":
        t += s[i]
boo = False
t += "b"
ans = 1
cur = 0
for i in range(0, len(t)):
    if not boo:
        if t[i] == "a":
            cur = 2
            boo = True
    else:
        if t[i] == "a":
            cur += 1
        else:
            ans *= cur
            ans %= 1000000007
            boo = False
print((ans - 1) % 1_000_000_007)
