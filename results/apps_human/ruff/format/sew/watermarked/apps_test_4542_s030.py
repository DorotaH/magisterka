prev = "0"
S = ""
for c in input():
    if prev != c:
        S += c
    prev = c
print(len(S) - 1)
