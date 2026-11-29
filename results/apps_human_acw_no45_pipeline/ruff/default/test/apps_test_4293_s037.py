# 129a


def atc_129a(input_value: str) -> int:
    PQR = input_value.split(" ")
    P = int(PQR[0])
    Q = int(PQR[1])
    R = int(PQR[2])

    return min(P + Q, R + P, R + Q)


input_value = input()
print(atc_129a(input_value))
