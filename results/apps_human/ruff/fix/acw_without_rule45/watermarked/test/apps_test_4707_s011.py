s = list(map(int, input()))
count = sum(bool(s[i] == 1)
        for i in range(len(s)))
print(count)
