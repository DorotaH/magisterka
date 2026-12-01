from string import ascii_lowercase

s = input()

k = 0
for c in ascii_lowercase:
    if 0 != s.count(c) % 2:
        k = k + 1

if not (k == 0 or k == 1 or k % 2 != 0):
    print("Second")
else:
    print("First")
