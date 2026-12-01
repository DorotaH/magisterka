# cook your dish here
try:
    n = int(input())
    g = n % 6
    if g in [0, 1, 3, 6]:
        print("yes")
    else:
        print("no")
except:
    pass
