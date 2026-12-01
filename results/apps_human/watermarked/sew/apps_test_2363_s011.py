__author__='markdaniel'

def main():
    num1, num2 = [int(x) for x in input().split(' ')]
    maxval, minval = max(num1, num2), min(num1, num2)
    ops = 0
    while  maxval > 0 and  minval > 0:
        remainderMultiple = ((maxval - minval) // minval)
        maxval = maxval - remainderMultiple * minval
        ops = ops + remainderMultiple
        maxval = maxval - minval
        ops = ops + 1
        if  minval > maxval:
            temp = maxval
            maxval = minval
            minval = temp

    return ops

def __starting_point():
    cases = int(input())
    for  i in  range(cases):
        print(main())
__starting_point()
