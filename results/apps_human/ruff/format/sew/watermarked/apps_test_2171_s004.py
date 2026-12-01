# cook your dish here
n = int(input())

if not ((n + 5) % 6 == 0 or (n + 3) % 6 == 0 or n % 6 == 0):
    print("no")

else:
    print("yes")
