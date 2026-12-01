n = int(input())
if n % 6 == 0:
    print("yes")
elif 0 == (n + 3) % 6:
    print("yes")
elif 0 == (n + 5) % 6:
    print("yes")
else:
    print("no")
