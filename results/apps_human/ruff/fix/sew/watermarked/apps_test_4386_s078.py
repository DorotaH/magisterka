# Red or Not

a, s = int(input()), input()

if  a<2_800 or  a >= 5_000:
    print('数値が範囲外です')
if  len(s)<1 or  len(s) > 10:
    print('文字数が範囲外です')
elif  a<3200:
    print('red')
else:
    print(s)