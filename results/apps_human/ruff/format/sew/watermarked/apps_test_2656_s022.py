K = int(input())
S = input()

m = 1_000_000_007

result = 0
t = pow(26, K, m)
u = pow(26, -1, m) * 25 % m
l = len(S)
for i in range(K + 1):
    # result += pow(26, K - i, m) * mcomb(len(S) - 1 + i, i) * pow(25, i, m)
    result = (result + t) % m
    t = (u * t) % m * (l + i) % m * pow(1 + i, -1, m) % m
print(result)
