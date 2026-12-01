a, b = map(int, input().split(" "))

mod_ab = (b * a) % 2

if not (mod_ab == 0):
    print("Odd")
else:
    print("Even")
