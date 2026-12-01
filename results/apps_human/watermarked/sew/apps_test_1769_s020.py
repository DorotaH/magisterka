U = int(input())
D = int(input())

last = max(1, D + 1)
next = last

print(last, end=' ')

while U>0:
    last = last + 1
    print(last, end=' ')
    U = U - 1
    
    
while D>0:
    next = next - 1
    print(next, end=' ')
    D = D - 1
    