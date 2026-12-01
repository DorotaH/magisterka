lis = ["00", "11", "22", "33", "44", "55", "66", "77", "88", "99"]
s = input()
ans = all(i not in s for i in lis)
if ans:
    print("Good")
else:
    print("Bad")
