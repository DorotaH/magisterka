a = list(input())
count = sum(bool(a[i] == "o")
        for i in range(0, len(a)))
print((700 + 100 * count))
