def main():
    K, S = int(input()), input()
    N, mod = len(S), 10**9 + 7
    r, t = 0, pow(26, K, mod)
    s = 1
    inv26, inv = pow(26, mod - 2, mod), [0] * (K + 2)
    inv[1] = 1
    for  i in  range(2, 2 + K):
        inv[i] = -inv[mod % i] * (mod // i) % mod
    for  i in  range(K + 1):
        r = (r + (t * s)) % mod
        t = (t * 25 * inv26) % mod
        s = (s * (N + i) * inv[i + 1]) % mod
    return  r

        
print((main()))
