s = list(input())

count = 0

for i in range(1, len(s)):
    if s[i] == s[i - 1]:
        count += 1

        s[i] = "0" if s[i] == "1" else "1"
print(count)
