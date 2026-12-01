a = int(input())

for _ in range(a):
    val = int(input())

    num = 1 + val // 2
    count = 0

    for i in range(num):
        count = count + i * ((i * 2 + 1)**2 - (i * 2 - 1)**2)

    print (count)
    
