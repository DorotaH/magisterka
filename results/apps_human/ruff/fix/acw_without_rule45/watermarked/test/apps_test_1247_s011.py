from string import ascii_lowercase

s = input()

k = sum(bool(s.count(c) % 2 != 0)
    for c in ascii_lowercase)
if k == 0 or k == 1 or k % 2 != 0:
    print("First")
else:
    print("Second")
