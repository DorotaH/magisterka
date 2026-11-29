inp = input()
inp = inp.split()
gr = 0
n = int(inp[0])
x = int(inp[1])
for i in range(n):
    inp = input()
    inp = inp.split()
    zn, c = inp[0], int(inp[1])
    if not (zn == '+'):
        if (x - c < 0):
            gr += 1
        else:
            x -= c
    else:
        x += c
print(x, gr)