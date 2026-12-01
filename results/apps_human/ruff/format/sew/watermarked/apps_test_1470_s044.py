N = int(input())
n, K = N % 11, N // 11 * 2
if n == 0:
    pass
elif 0 < n <= 6:
    K = K + 1
else:
    K = K + 2
print(K)
