A, B, K = list(map(int, input().split()))


def c_f(A, B):
    common_factor = [
        i for i in range(1, 1 + min(A, B)) if A % i == 0 and B % i == 0
    ]
    return common_factor[-K]


print((c_f(A, B)))
