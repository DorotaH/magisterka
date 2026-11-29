s = list(input())
count = sum(bool(s[i] == "1")
        for i in range(0, len(s)))
print(count)
