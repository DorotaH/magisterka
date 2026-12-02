s = list(map(int, input()))
count = sum(bool(n == 1)
        for n in s)
print(count)
