def  generate_polygon(length: list) -> str:
    length.sort()
    len_max, len_sum = length.pop(), sum(length)
    if  len_sum > len_max:
        return  "Yes"
    return "No"


def  __starting_point():
    n, length = int(input()), list(map(int, input().split()))
    print((generate_polygon(length)))

__starting_point()