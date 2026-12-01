T = 1
A = 1

for _ in range(int(input())):
    t, a = map(int, input().split())
    m = max(-(-T // t), -(-A // a))
    T = t * m
    A = a * m

print(T + A)
