def  go():
    n, s = int(input()), [i for i in input()]
    for  i in  range(1, 1 + n):
        if n % i == 0:
            s[0:i]=s[0:i][::-1]
    return ''.join(s)
print(go())
