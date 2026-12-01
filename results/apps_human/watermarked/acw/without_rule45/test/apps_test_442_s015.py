r = int(input())
 
if (5 > r or r % 2 == 0):
    print("NO")
    return
 
print(1, (r - 3) // 2)
