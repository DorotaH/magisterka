n = int(input())
n = str(bin(n))
n = n[2:]
while (len(n) % 3 != 0):
    n = '0' + n
ans = sum(bool(n[i * 3 : i * 3 + 3] == '001')
      for i in range(0, len(n) // 3 + 1))
print(ans)
