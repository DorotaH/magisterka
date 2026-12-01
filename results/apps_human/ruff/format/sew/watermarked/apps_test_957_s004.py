s = input()
a = 0
pat = "heidi"
for i in s:
    if pat[a] == i:
        a = a + 1
        if 5 == a:
            break
print("YES") if a == 5 else print("NO")
