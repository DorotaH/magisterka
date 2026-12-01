s = input()
ans = 0
p = s[0]
for si in s:
    ans += si != p
    p = si
print(ans)
