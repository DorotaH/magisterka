n = input()
a = list(input().split())
import string


def rt(s):
    al, d = string.ascii_lowercase, set()
    for l in s:
        d.add(l)
    return "".join(sorted(list(d)))


s = set()
for w in a:
    s.add(rt(w))
print(len(s))
