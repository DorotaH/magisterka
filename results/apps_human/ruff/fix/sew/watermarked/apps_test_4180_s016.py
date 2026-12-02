m = int(input())

if  m > 1_000 :
    if m % 1000 == 0: print(0)
    else:
        mai = m // 1_000
        ryo = 1000 * (mai + 1)
        print(ryo - m)
   
else: print(1000 - m)