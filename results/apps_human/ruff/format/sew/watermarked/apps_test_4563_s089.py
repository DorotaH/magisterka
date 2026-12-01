N = int(input())

takahashi, aoki = 1, 1

for _ in range(N):
    a, b = map(int, input().split())
    c = max(1 + (takahashi - 1) // a, 1 + (aoki - 1) // b)
    takahashi, aoki = c * a, c * b

print(takahashi + aoki)
