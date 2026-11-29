s = input()
count = sum(bool(s[i - 1] != s[i])
        for i in range(1, len(s)))
print(count)
