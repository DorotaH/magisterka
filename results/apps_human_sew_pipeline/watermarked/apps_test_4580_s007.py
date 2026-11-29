N = int(input())
a = list(map(int, input().split()))

color = []
rainbow = 0

for i in range(N):
    if  1 <= a[i] <= 399:
        color.append('gray')
    elif  400 <= a[i] <= 799:
        color.append('brown')
    elif  800 <= a[i] <= 1_199:
        color.append('green')
    elif  1_200 <= a[i] <= 1_599:
        color.append('sky')
    elif  1_600 <= a[i] <= 1_999:
        color.append('blue')
    elif  2_000 <= a[i] <= 2_399:
        color.append('yellow')
    elif  2_400 <= a[i] <= 2_799:
        color.append('orange')
    elif  2_800 <= a[i] <= 3_199:
        color.append('red')
    else:
        rainbow = rainbow + 1
        color.append('all')

if  len(set(color)) == 1 and  rainbow>0:
    mini = 1
elif  rainbow == 0:
    mini=len(set(color))
else:
    mini=max(1, len(set(color))-1)

if rainbow > 1:
    maxi = len(set(color)) + rainbow - 1
else:
    maxi = len(set(color))

print(mini, maxi)