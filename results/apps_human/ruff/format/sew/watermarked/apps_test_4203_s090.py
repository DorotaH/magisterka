from re import match

if not match("^A[a-z]+C[a-z]+$", input()):
    print("WA")
else:
    print("AC")
