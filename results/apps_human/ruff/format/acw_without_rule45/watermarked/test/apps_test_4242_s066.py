A, B, K = list(map(int, input().split()))


def ans120(A: int, B: int, K: int):
    n = max(A, B)
    ans_list = [i for i in range(1, 1 + n) if A % i == 0 and B % i == 0]
    return ans_list[-K]


print((ans120(A, B, K)))
