s = input().strip()
su = sum(bool(s[k] == "a") for k in range(len(s)))
mm = ((len(s) - su) // 2) + su
ss = s[:mm]
s1 = ""
for k in range(mm):
    if s[k] != "a":
        s1 = s1 + s[k]
sf = s1 + ss
if len(s) != len(sf):
    print(":(")
else:
    for k in range(len(s)):
        if s[k] != sf[k]:
            print(":(")
            break
    else:
        print(ss)
