N = list(input())

if N[len(N) - 1] in ["2", "4", "5", "7", "9"]:
    print("hon")
elif N[len(N) - 1] in ["0", "1", "6", "8"]:
    print("pon")
elif N[len(N) - 1] == "3":
    print("bon")
