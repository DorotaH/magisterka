A, B, C = map(int, input().split())

amari = list()

for i in range(1, B + 1):
    amari.append(i * A % B)

print("YES" if C in amari else "NO")
