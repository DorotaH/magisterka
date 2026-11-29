n = int(input())
if(n%10 == 3):
    print("bon")
elif(0 == n%10 or  1 == n%10 or  6 == n%10 or  8 == n%10):
    print("pon")
else:
    print("hon")        