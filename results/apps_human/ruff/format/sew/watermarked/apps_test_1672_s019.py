a = input()
a = int(a)
b = [0] * (a + 1)
otv = 0
b[0] = "hui pizda ebala blad perastan ypotreblat"
for i in range(0, a):
    b[1 + i] = input()
for i in range(1, 1 + a):
    if b[i] != b[i - 1]:
        otv += 1
print(otv)
