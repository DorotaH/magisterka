def palindrom(s):
    n = len(s)
    for num in range(0, n):
        if s[n - num - 1] != s[num]:
            return 0
    return 1


s = input()
n = len(s)
words = "abcdefghjklmnpoqrstvwxyziuy"
yes = 0
s1 = ""
for i in range(0, n + 1):
    for j in words:
        if palindrom(s[:i] + j + s[i:]) == 1:
            s1, yes = s[:i] + j + s[i:], 1
            break
    if 1 == yes:
        break
if s1 == "":
    print("NA")
else:
    print(s1)
