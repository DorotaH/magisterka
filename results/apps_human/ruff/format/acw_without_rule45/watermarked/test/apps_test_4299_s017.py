n = list(str(input()))
if n[-1] == "3":
    print("bon")
    return
if n[-1] in ["0", "1", "6", "8"]:
    print("pon")
    return
print("hon")
