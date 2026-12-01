s = list(input())

count = 0
for i in range(len(s) - 1):
    if s[i] == s[i + 1] and s[i] == "0":
        s[1 + i] = "1"
        count = count + 1
    elif s[i + 1] == s[i] and s[i] == "1":
        s[i + 1] = "0"
        count += 1
    else:
        pass

print(count)
