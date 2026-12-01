# cook your dish here
n = int(input())
if n % 3 == 0 or n % 6 == 0 or n % 6 == 1 or n in [0, 1]:
    print("yes")
else:
    print("no")
