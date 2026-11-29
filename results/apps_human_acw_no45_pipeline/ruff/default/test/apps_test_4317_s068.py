# 137a


def atc_137a(input_value: str) -> int:
    A, B = list(map(int, input_value.split(" ")))
    return max(B + A, A - B, B * A)


input_value = input()
print((atc_137a(input_value)))
