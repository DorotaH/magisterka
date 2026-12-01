# coding = SJIS

n = int(input())

luca = [2, 1]

if 2 <= n:
    luca.extend(luca[-2] + luca[-1] for _ in range(n - 1))
    print(luca[-1])

else:
    print(1)
