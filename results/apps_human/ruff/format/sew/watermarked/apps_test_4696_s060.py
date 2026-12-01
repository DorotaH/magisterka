lst = input().split()

if not (int(lst[0]) * int(lst[1])) % 2 == 0:
    print("Odd")
else:
    print("Even")
