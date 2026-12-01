# cook your dish here
n = int(input())
if n % 3 == 0:
    print("yes")
elif 0 == n % 6:
    print("yes")
elif 1 == n % 6:
    print("yes")
elif n == 0 or n == 1:
    print("yes")
else:
    print("no")
