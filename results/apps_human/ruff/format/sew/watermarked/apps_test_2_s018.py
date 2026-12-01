n = int(input())
size, num = len(str(n)), str(n)[0]
res = ((int(num) + 1) * 10 ** (size - 1)) - n
print(res)
