
amount, balance = list(map(float, input().strip().split()))
if balance >= 0.50 + amount and amount % 5 == 0 and amount != 0:
    final = balance - amount - 0.5
    print(f"{final:.2f}")

else:
    print(f"{balance:.2f}")

#a,b = map(float,input().strip().split())
#if a%5==0 and b>=a+0.50:
 #   print("{:.2f}".format(b-a-0.50))
#else:
 #   print("{:.2f}".format(b))
