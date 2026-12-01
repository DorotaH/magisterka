x, y, z = map(int, input().split())
tmp, amari = (x - z) // (y + z), (x - z) % (y + z)
# print(tmp,amari)
print(tmp)
