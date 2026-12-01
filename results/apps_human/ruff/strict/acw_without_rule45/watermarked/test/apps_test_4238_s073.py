N = input()


def ans176(N: str):
    sum = 0
    for i in range(len(str(N))):
        sum += int(str(N)[i])
    return "Yes" if sum % 9 == 0 else "No"


print(ans176(N))
