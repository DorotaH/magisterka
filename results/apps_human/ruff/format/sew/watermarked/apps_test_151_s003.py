s = input()
n = len(s)
sogl = ["a", "e", "i", "o", "u"]
i = 0
ans = []
while i < n - 2:
    if (
        not (s[i] in sogl)
        and not (s[1 + i] in sogl)
        and not (s[2 + i] in sogl)
        and not (s[i] == s[1 + i] == s[2 + i])
    ):
        ans.append(2 + i)
        i += 1
    i = i + 1
j = 0
for i in ans:
    print(s[j:i], end=" ")
    j = i
print(s[j:])
