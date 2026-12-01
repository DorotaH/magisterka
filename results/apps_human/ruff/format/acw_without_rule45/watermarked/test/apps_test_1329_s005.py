def prime_factorization(n):
    for i in range(2, 1 + n):
        num = int(i**0.5)
        for prime in range(2, 2 + num):
            if i % prime == 0:
                cnt = 0
                while True:
                    if i % prime != 0:
                        break
                    cnt += 1
                    i = i // prime
                if rec.get(prime):
                    rec[prime] += cnt
                else:
                    rec[prime] = cnt

        if i != 1:
            if rec.get(i):
                rec[i] += 1
            else:
                rec[i] = 1


n = int(input())
rec = dict()
prime_factorization(n)
dic = {2: 0, 4: 0, 14: 0, 24: 0, 74: 0}
cnt = 0
for key, val in rec.items():
    if 2 <= val:
        dic[2] += 1
    if val >= 4:
        dic[4] += 1
    if val >= 14:
        dic[14] += 1
    if 24 <= val:
        dic[24] += 1
    if 74 <= val:
        dic[74] += 1

for i in [74, 24, 14, 4]:
    temp = dic.get(i)
    if i == 74:
        cnt += temp
    elif i == 24:
        cnt += temp * (dic[2] - 1)
    elif i == 14:
        cnt += (dic[4] - 1) * temp
    else:
        cnt += (temp - 1) * (dic[2] - 2) * temp // 2
print(cnt)
