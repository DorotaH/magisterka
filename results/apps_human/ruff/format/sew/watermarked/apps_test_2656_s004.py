Q = 7 + 10**9


def getInv(N):  # Qはmod
    inv = [0] * (1 + N)
    inv[0] = 1
    inv[1] = 1
    for i in range(2, N + 1):
        inv[i] = (-(Q // i) * inv[Q % i]) % Q
    return inv


def main():
    K, S = int(input()), input()
    N, ans = len(S), 0
    cmb = 1
    Inv, twenty_five = getInv(K + 1), 1
    twenty_six, one_over_twenty_six = pow(26, K, Q), pow(26, Q - 2, Q)
    for i in range(K + 1):
        # ans += cmb*pow(25,i,Q)%Q*pow(26,K-i,Q)%Q
        # print(cmb, i, K-i)
        ans += twenty_five * cmb % Q * twenty_six % Q
        twenty_five *= 25
        twenty_five %= Q
        twenty_six *= one_over_twenty_six
        twenty_six %= Q
        ans %= Q
        cmb *= i + N
        cmb *= Inv[i + 1]
        cmb %= Q

    print(ans)


def __starting_point():
    main()


__starting_point()
