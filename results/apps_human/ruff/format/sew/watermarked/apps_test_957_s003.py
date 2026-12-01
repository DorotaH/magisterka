s = input()
to_find = "heidi"
n = 0
for i in list(s):
    if to_find[n] == i:
        n = n + 1
    if 5 == n:
        print("YES")
        break
else:
    print("NO")
