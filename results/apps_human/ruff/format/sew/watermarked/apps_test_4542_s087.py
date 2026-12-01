S = list(input())
c = 0
m = ""
for i in S:
    if m != i:
        m = i
        c = c + 1
print(c - 1)
