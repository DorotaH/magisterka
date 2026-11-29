N = int(input())


def low_divisors(N):
    K = 1
    low_divs = []
    while N >= K**2:
        if N % K == 0:
            low_divs.append(K)
        K += 1

    return low_divs


L_divs = low_divisors(N)
D = [N // L_divs[i] + L_divs[i] for i in range(len(L_divs))]
print(min(D) - 2)
