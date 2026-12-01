N = input()


def ans176(N: str):
    sum = 0
    for i in range(len(str(N))):
        sum = sum + int(str(N)[i])
    if not sum % 9 == 0:
        return "No"
    else:
        return "Yes"


print(ans176(N))
