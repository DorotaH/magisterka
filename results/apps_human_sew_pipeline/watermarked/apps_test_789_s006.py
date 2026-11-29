def generate(num, pref):
    nonlocal res
    if not num == 0:
        generate(num - 1, pref + '4')
        generate(num - 1, pref + '7')
    else:
        res += 1
        if pref == n:
            print(res)
            return

n = input()
num = len(n)
res = 0
for i in range(1, num):
    res += 2 ** i
generate(num, '')
print(res)
