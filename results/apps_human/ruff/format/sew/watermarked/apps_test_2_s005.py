y = input()
ly, iy = len(y), int(y)
td = iy / (10 ** (ly - 1))
# print(ly,iy,td)
if not (td == 9):
    print((int(y[0]) + 1) * (10 ** (ly - 1)) - iy)
else:
    print(10**ly - iy)
