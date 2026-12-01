s = input()
n = len(s)
t = s.lower()
if s[0] == "A" and s.count("C") == 1 and s[1] != "C" and s[n - 1] != "C":
    cnt = sum(bool(s[i] != t[i]) for i in range(n))
    if cnt == 2:
        print("AC")
        return
print("WA")
