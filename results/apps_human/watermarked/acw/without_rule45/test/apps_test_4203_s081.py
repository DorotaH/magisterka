a = input()
b = sorted(a)
print("AC" if a[0] == "A" and "C" in a[2:-1] and "Z" < b[2] else "WA")
