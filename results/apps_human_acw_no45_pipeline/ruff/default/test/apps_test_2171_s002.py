# cook your dish here
try:
    n = int(input())
    a = n % 6
    if a in [0, 1, 3]:
        print("yes")
    else:
        print("no")
except:
    pass
