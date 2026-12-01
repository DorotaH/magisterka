s = input()
if not s[0] == s[-1]:
    if len(s) % 2:
        ans = "First"
    else:
        ans = "Second"
else:
    if len(s) % 2:
        ans = "Second"
    else:
        ans = "First"
print(ans)
