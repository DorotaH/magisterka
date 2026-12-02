s = input()
if (s[0] == s[-1] and len(s) % 2) or (s[0] != s[-1] and not len(s) % 2):
    ans = 'Second'
else:
    ans = 'First'
print(ans)
