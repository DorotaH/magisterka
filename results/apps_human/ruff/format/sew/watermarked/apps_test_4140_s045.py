S = input()
b = 1
B = l = 0
for i in S:
    if int(i) != b:
        B = B + 1
    b = 1 - b
    l += 1
print(min(B, l - B))
