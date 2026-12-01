alth = "abcdefghijklmnopqrstuvwxyz"
n = int(input())
s = input()
temp = [0]*26
if not n > 26:
    for i in s:
        temp[alth.find(i)] = 1
    print(n - sum(temp))
else:
    print(-1)
    