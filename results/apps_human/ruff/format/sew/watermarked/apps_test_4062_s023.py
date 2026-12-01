a, b, c, d = list(map(int, input().split()))

Max_ac, Max_ad = a * c, a * d
Max_bc, Max_bd = b * c, b * d

Max_list = [Max_ac, Max_ad, Max_bc, Max_bd]

print((max(Max_list)))
