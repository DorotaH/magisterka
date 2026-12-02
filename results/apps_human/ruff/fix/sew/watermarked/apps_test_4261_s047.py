#   Transfer

a, b, c = list(map(int, input().split()))

residue = c - (a - b)
residue = max(residue, 0)

print(residue)

