n = input()
count = sum(bool(i == "o")
        for i in n)
print((700 + 100 * count))
