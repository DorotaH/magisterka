n = list(input())

i = len(n) - 1

if n[i] == "3":
    print("bon")
elif n[i] in ["0", "1", "6", "8"]:
    print("pon")
else:
    print("hon")
