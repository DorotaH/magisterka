# 81
data = list(input())
c = 0
for i in range(0, len(data)):
    if data[i] == "1":
        c = 1 + c
print(c)
