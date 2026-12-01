n = str(1 + int(input()))
if not n.count("0") + 1 == len(n):
    print((int(n[0]) + 1) * 10 ** (len(n) - 1) - int(n) + 1)
else:
    print(1)
