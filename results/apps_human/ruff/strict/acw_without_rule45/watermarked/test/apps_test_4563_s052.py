N = int(input())
t = a = 1
for _ in range(N):
    T, A = list(map(int, input().split()))
    num = max(-(-t // T), -(-a // A))
    t, a = T * num, A * num

print((t + a))
