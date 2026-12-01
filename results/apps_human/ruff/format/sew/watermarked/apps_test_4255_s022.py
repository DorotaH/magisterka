# 116a


def atc_116a(input_value: str) -> int:
    tri_length = []
    for ai in input_value.split(" "):
        tri_length.append(int(ai))
    tri_length.sort()
    return int((tri_length[1] * tri_length[0] / 2))


input_value = input()
print((atc_116a(input_value)))
