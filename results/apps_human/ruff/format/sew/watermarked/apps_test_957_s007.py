x = input()
y = "heidi"
z = ""
j = 0
for i in y:
    t = True
    while j < len(x) and t:
        if i == x[j]:
            z += i
            t = False
        j = j + 1
else:
    if not y == z:
        print("NO")
    else:
        print("YES")
