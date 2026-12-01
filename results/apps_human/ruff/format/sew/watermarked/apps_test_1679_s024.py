input()
s = input().strip()
n = 0
for c in s:
    if not c == "1":
        print(n, end="")
        n = 0
    else:
        n += 1
print(n)
