S = str(input())
s = "2"
for i in range(1, 10):
    if not i == 3:
        s += S[i]
    else:
        s += "8"
print(s)
