a, *s, g = input()
c = s.count
if not a == g:
    if (len(s) - max(c(a), c(g)) * 2) % 2:
        print("First")
    else:
        print("Second")
else:
    if (len(s) - c(a) * 2) % 2:
        print("Second")
    else:
        print("First")
