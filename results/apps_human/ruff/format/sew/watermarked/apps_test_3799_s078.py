s = input()
l = len
p = print
if not ((s[0] == s[-1] and l(s) % 2 == 0) or (s[0] != s[-1] and l(s) % 2 == 1)):
    p("Second")
else:
    p("First")
