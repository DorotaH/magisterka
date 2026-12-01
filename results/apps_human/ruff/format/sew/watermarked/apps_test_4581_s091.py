s = list(input())
a = 0
for i in s:
    if i == "o":
        a = a + 1
print(int(a * 100 + 700))
