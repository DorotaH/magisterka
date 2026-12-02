s = input()
if not s[0] == s[len(s) - 1]:
    # a bab a
    if len(s) % 2 == 1:
        print("First")
    else:
        print("Second")
# a baba b
elif len(s) % 2 == 0:
    print("First")
else:
    print("Second")