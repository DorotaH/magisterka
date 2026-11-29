n = int(input())
lyca = [2, 1]
lyca.extend(lyca[i - 2] + lyca[i - 1] for i in range(2, 87))
print(lyca[n])
