import collections


def palindromic(f, l):
    return len(odds(f)) == 0 if l % 2 == 0 else len(odds(f)) == 1


def odds(f):
    return [k for (k, v) in list(f.items()) if v % 2 == 1]


def evens(f):
    return [k for (k, v) in list(f.items()) if v % 2 == 0 and 0 < v]


s = input()
f = collections.defaultdict(int)
l = len(s)

# count character frequencies in s
for c in s:
    f[c] += 1

while not palindromic(f, l):
    o = odds(f)

    # if there are too many odds, remove one
    if 1 <= len(o):
        f[o[0]] -= 1
    else:
        f[evens(f)[0]] -= 1

    l -= 1

print("First" if (len(s) - l) % 2 == 0 else "Second")
