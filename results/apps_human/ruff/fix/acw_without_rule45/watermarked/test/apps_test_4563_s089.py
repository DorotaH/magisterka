N = int(input())

takahashi, aoki = 1, 1

for _ in range(N):
    a, b = map(int, input().split())
    c = max(1 + (takahashi - 1) // a, (aoki - 1) // b + 1)
    takahashi = a * c
    aoki = b * c

print(aoki + takahashi)
