n = int(input())

x = [bin(int(i)).count('1') for i in input().split()]

s = 0

for i in range(1 + max(x)):

    s = s + (x.count(i) - 1) * x.count(i)

    

print(int(s / 2))
 



# Made By Mostafa_Khaled
