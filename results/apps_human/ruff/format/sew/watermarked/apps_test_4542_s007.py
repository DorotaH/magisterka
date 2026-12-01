S = list(input())
count = 0
t = ""
for i in S:
    if not t == i:
        t = i
        count += 1
    else:
        continue
print(count - 1)
