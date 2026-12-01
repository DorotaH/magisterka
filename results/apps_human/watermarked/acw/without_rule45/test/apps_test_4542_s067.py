from itertools import groupby


# RUN LENGTH ENCODING str -> tuple
def runLengthEncode(S: str):
    grouped = groupby(S)
    return [(k, str(len(list(v)))) for k, v in grouped]


# RUN LENGTH DECODING tuple -> str
def runLengthDecode(L: "list[tuple]"):
    return "".join(int(n) * c for c, n in L)


# RUN LENGTH ENCODING str -> list
def rle_list(S: str):
    grouped = groupby(S)
    return "".join(k for k, v in grouped)


def main():
    ss = input()
    rle = rle_list(ss)
    ans = len(list(rle)) - 1
    print(ans)


def __starting_point():
    main()


__starting_point()
