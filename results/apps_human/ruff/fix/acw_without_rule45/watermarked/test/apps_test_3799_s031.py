n = input()
if (len(n) % 2 == 0 and n[0] != n[-1]) or (len(n) % 2 != 0 and n[0] == n[-1]):
    print("Second")
else:
    print("First")
