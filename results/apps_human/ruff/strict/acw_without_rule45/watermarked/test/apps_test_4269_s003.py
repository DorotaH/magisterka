num = input()
c = any(num[i] == num[i - 1] for i in range(1, len(num)))
if c == True:
    print("Bad")
else:
    print("Good")
