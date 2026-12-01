n = int(input())
t, a = 1, 1
import math

for _ in range(n):
    T, A = map(int, input().split())
    k = (T + t - 1) // T
    m = (a + A - 1) // A
    x = max(k, m)
    t, a = T * x, A * x
print(t + a)
