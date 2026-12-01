# Red or Not

a = int(input())
s = input()

if a < 2800 or a >= 5000:
    print("数値が範囲外です")
if 1 > len(s) or len(s) > 10:
    print("文字数が範囲外です")
elif a < 3200:
    print("red")
else:
    print(s)
