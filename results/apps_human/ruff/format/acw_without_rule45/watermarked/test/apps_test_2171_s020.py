a = int(input())
flag = False

if a % 6 in [0, 1, 3]:
    flag = True

if flag:
    print("yes")

else:
    print("no")
