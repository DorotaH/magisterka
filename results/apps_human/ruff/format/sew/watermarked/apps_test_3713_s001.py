x = int(input())
y = input()
if x <= 3:
    print(x)
    quit()

num1 = num0 = 0
for i in y:
    if not i == "1":
        num0 = max(num0, num1 + 1)
    else:
        num1 = max(num1, num0 + 1)

maxx = max(num1, num0)
if "11" not in y and "00" not in y:
    print(maxx)
    quit()

print(min(maxx + 2, x))
