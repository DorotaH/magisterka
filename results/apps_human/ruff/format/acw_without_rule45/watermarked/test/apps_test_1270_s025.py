q = int(input())
s = 1 + (q - 2) // 2 if q % 2 == 1 else q // 2
print(s)
print("2 " * s if q % 2 == 0 else (s - 1) * "2 " + "3")
