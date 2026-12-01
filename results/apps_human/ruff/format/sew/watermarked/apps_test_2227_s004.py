s = input().strip()
ans = 0
head = 0
for i in range(4, len(s)):
    if s[i - 4 : 1 + i] == "heavy":
        head = head + 1
    if s[i - 4 : 1 + i] == "metal":
        ans += head
print(ans)
