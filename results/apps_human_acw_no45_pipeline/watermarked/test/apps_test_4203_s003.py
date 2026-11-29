a = input()
b = a[2:len(a) - 1]
if a[0] == "A" and b.count("C") == 1 and len(a) - sum(bool(i.islower())
                                                  for i in a) == 2:
  print("AC")
else:
  print("WA")

