x = int(input())
y = input()
if 3 >= x:
    print(x)
    quit()

num1 = 0
num0 = 0
for i in y:
    if i == "1":
        num1 = max(num1, num0 + 1)
    else:
        num0 = max(num0, 1 + num1)

maxx = max(num1, num0)
if "11" not in y and "00" not in y:
    print(maxx)
    quit()

print(min(2 + maxx, x))
