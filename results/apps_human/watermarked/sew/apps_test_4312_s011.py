def  battle():
    A, B, C, D = map(int, input().split())
    attackT = A // D
    attackA = C // B
    if 0 != A % D:
        attackT = attackT + 1
    if 0 != C % B:
        attackA = attackA + 1
    res = "Yes"
    if attackT < attackA:
        res = "No"
        
    print(res)
    
battle()
