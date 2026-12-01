# coding = SJIS

n = int(input())

luca = [2, 1]

if not n >= 2:
    print(1)

else:
    for i in range(n - 1):
        luca.append(luca[-1] + luca[-2])
    print(luca[-1])
