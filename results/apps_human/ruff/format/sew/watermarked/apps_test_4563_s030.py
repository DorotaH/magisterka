n = int(input())
t, a = 1, 1
import math

for _ in range(n):
    T, A = map(int, input().split())
    k, m = (T + t - 1) // T, (A + a - 1) // A
    x = max(k, m)
    t, a = x * T, x * A
print(t + a)
