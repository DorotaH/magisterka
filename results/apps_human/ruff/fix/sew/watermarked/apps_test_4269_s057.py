S = input()

code_list = [code for code in S]

answer = code_list[0] != code_list[1] != code_list[2] != code_list[3]

if not answer:
    print( "Bad" )
else:
    print( "Good" )