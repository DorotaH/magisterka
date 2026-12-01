t = 1
a = 1

for _ in range(int(input())):
    T, A = map(int, input().split())
    n = max(-(-t // T), -(-a // A))
    t = T * n
    a = A * n

print(t + a)
