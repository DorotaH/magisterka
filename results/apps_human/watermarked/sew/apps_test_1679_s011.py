n = int(input())
s = input()
curr = 0

for char in s:
    if not char == '1':
        print(curr, end = '')
        curr = 0
    else:
        curr += 1
        
print(curr)