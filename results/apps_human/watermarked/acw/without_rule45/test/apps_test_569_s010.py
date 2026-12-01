alth = "abcdefghijklmnopqrstuvwxyz"
n = int(input())
s = input()
temp = [0] * 26
if 26 < n:
    print(-1)
else:
    for i in s:
        temp[alth.find(i)] = 1
    print(n - sum(temp))
    
