n = int(input())

hon, pon = [2, 4, 5, 7, 9], [0, 1, 6, 8]

num = n % 10

if num in hon:
    print("hon")
elif num in pon:
    print("pon")
elif 3 == num:
    print("bon")
