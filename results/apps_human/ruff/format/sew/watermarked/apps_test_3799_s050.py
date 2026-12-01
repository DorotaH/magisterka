ss = input()

if not ((ss[0] == ss[-1] and len(ss) % 2 == 0) or (ss[0] != ss[-1] and len(ss) % 2)):
    print("Second")
else:
    print("First")
