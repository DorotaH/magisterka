numline = input().split(" ")
a = int(numline[0])
b = int(numline[1])

numline = input().split(" ")
numlis = [int(numline[i]) for i in range(a)]
numlis.sort()

result = sum(numlis[i] for i in range(b))
print(result)
