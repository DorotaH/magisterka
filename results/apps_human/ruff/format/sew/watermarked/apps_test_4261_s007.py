# 136a
def atc_136a(input_v: str) -> int:
    ABC = input_v.split(" ")
    A, B = int(ABC[0]), int(ABC[1])
    C = int(ABC[2])

    D = C - (A - B)

    if not D < 0:
        return D
    else:
        return 0


abc = input()
print(atc_136a(abc))
