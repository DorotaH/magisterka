# フェルマーの小定理
def main():
    from builtins import pow

    K, S = int(input()), input()

    m = 1000000007

    result = 0
    t, u = pow(26, K, m), pow(26, -1, m) * 25 % m
    l = len(S)
    for i in range(0, K + 1):
        # result += pow(26, K - i, m) * mcomb(len(S) - 1 + i, i) * pow(25, i, m)
        result = (result + t) % m
        t = (t * u) % m * (i + l) * pow(i + 1, -1, m) % m
    print(result)


main()
