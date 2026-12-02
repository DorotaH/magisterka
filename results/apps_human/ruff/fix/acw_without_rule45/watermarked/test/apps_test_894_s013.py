data = input().split(" ")
x = int(data[0])
y = int(data[1])

sign_x = -1
sign_y = -1

if x > 0:
    sign_x = 1
if y > 0:
    sign_y = 1

value = abs(y) + abs(x)

if sign_x == 1 and sign_y == 1:
    print("0 %s %s 0" % (sign_x * value, value * sign_y))
elif sign_x == 1 and sign_y == -1:
    print("0 %s %s 0" % (value * sign_y, sign_x * value))
elif (sign_x == -1 and sign_y == -1) or (sign_x == -1 and sign_y == 1):
    print("%s 0 0 %s" % (sign_x * value, value * sign_y))
