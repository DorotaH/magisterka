word = list(input())
n = int(len(word)) - 1
s = word[n]
if s in ("0", "1", "6", "8"):
    print("pon")
elif s == "3":
    print("bon")
else:
    print("hon")
