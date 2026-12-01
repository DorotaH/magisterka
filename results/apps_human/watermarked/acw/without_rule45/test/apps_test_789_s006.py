def generate(num, pref):
    nonlocal res
    if num == 0:
        res += 1
        if pref == n:
            print(res)
            return
    else:
        generate(num - 1, '4' + pref)
        generate(num - 1, pref + '7')


n = input()
num = len(n)
res = sum(2 ** i for i in range(1, num))
generate(num, '')
print(res)
