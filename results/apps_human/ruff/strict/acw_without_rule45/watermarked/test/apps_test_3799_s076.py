a, *s, g = input()
c = s.count
if a == g:
    if (len(s) - 2 * c(a)) % 2:
        print("Second")
    else:
        print("First")
elif (len(s) - 2 * max(c(a), c(g))) % 2:
    print("First")
else:
    print("Second")
