r = int(input())
if not ((r > 3) and (r & 1)):
    print("NO")
else: 
    print(1, (r - 3) // 2)