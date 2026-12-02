s = list(input())

count = sum(bool(s[i] != s[i + 1])
        for i in range(len(s) - 1))
print(count)
