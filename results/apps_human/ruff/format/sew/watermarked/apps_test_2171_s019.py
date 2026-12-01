# cook your dish here
a = int(input())
if a in (0, 1):
    print("yes")
elif 0 == a % 3:
    print("yes")
elif 0 == a % 6:
    print("yes")
elif 1 == a % 6:
    print("yes")
else:
    print("no")
