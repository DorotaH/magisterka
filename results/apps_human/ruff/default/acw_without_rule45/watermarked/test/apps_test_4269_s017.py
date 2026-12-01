S = input()
number = [2 * str(i) for i in range(0, 10)]

for j in number:
    if j in S:
        print("Bad")
        return
else:
    print("Good")
