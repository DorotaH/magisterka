s = input()
a = []
for i in range(len(s)-2):
    a.append(int(s[i]+s[1+i]+s[2+i]))
for i in range(len(a)):
    a[i]=abs(a[i]-753)
print(min(a))