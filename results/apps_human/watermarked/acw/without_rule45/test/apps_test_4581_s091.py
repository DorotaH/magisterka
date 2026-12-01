s = list(input())
a = sum(bool(i == "o")
    for i in s)
print(int(700 + a * 100))
