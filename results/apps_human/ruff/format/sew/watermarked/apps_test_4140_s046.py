s = input()
mae = ""
cnt = 0
for i in range(len(s)):
    if not mae == s[i]:
        mae = s[i]

    else:
        cnt += 1
        if s[i] == "0":
            mae = "1"
        else:
            mae = "0"

print(cnt)
