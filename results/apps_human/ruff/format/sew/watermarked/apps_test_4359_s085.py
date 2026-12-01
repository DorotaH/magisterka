def ans123(A: int, B: int, C: int, D: int, E: int):
    serch_list = [A, B, C, D, E]
    number = 0
    minnum = 0
    min = 1
    if 0 == A % 10 and 0 == B % 10 and 0 == C % 10 and 0 == D % 10 and 0 == E % 10:
        return A + B + C + D + E
    else:
        for i in range(5):
            x = serch_list[i]
            if 0 != x % 10 and -(-x // 10) * 10 - x >= min:
                min, number = -(-x // 10) * 10 - x, i
                minnum = x
        del serch_list[number]
    return (
        (-(-serch_list[0] // 10) * 10)
        + (-(-serch_list[1] // 10) * 10)
        + (-(-serch_list[2] // 10) * 10)
        + (-(-serch_list[3] // 10) * 10)
        + minnum
    )


A = int(input())
B = int(input())
C = int(input())
D = int(input())
E = int(input())
print((ans123(A, B, C, D, E)))
