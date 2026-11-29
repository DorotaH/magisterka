S = str(input())
s = "2"
for i in range(1, 10):
    s += "8" if i == 3 else S[i]
print(s)
