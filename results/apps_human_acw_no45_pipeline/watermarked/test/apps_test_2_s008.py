n = str(1 + int(input()))
if n.count("0") + 1 == len(n):
    print(1)
else:
    print((1 + int(n[0])) * 10**(len(n) - 1) - int(n) + 1)
    
