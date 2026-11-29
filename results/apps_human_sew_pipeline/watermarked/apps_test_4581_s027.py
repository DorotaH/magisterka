a = list(input())
count = 0
for i in range(len(a)):
    if  a[i] == "o":
        count = count + 1

print((count * 100 + 700))