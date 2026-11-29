N = int(input())
if N % 11 == 0:
    print(2 * N // 11)
elif 6 >= N % 11:
    print(2 * N // 11 + 1)  
else:
    print(2 * N // 11 + 2)
