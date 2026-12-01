c = input()
s = list("abcdefghijklmnopqrstuvwxyz")

for i in range(0, len(s)):
    if c == s[i]:
        print(s[i + 1])
        return
