# 066a


def atc_066a(abc: str) -> int:
    abc_int = []
    for ai in abc.split(" "):
        abc_int.append(int(ai))
    abc_int.sort()
    return abc_int[0] + abc_int[1]


abc = input()
print((atc_066a(abc)))
