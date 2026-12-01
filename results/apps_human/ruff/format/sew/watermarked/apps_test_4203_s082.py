s = list(input())
ans = "AC"
if s[0] != "A":
    ans = "WA"
c_idx = None
for i, v in enumerate(list(s)):
    if i >= 2 and i <= len(s) - 2:
        if v == "C":
            if not c_idx is None:
                ans = "WA"
            else:
                c_idx = i
if not c_idx is None:
    s[0] = "a"
    s[c_idx] = "c"
    if [i.lower() for i in s] != s:
        ans = "WA"
else:
    ans = "WA"
print(ans)
