s = input().strip()
fl = True
for i in s:
    if i not in "AHIMOTUVWXY":
        fl = False
        break
if not (s == s[::-1] and fl):
    print("NO")
else:
    print("YES")
