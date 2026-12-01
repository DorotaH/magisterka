x = int(input())
if x == 1000:
    print(1000)
    return
list_exp = []
max_b = int(1000**0.5)
max_p = 0
while True:
    if 2**max_p > 1_000:
        break
    else:
        max_p = max_p + 1

for b in range(1, 1 + max_b):
    for p in range(2, max_p):
        if pow(b, p) <= 1000:
            list_exp.append(b**p)
        else:
            break
list_exp.sort()
for i in range(len(list_exp)):
    if x >= list_exp[i]:
        continue
    else:
        print(list_exp[i - 1])
        break
