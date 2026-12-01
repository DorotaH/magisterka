cubecount=input()
cubies = [input().split(" ") for i in range(int(cubecount))]

count=0
while count<1000:
    p, candidate = False, str(count+1)
    if  1+count<10:
        for  cube in  cubies:
            if  candidate in  cube:
                p = True
    elif  count+1<100:
        for  cube in  cubies:
            if  candidate[0] in  cube:
                cubieb=cubies.copy()
                cubieb.remove(cube)
                for cubeb in cubieb:
                    if  candidate[1] in  cubeb:
                        p = True
    else:
        for cube in cubies:
            if  candidate[0] in  cube:
                cubieb=cubies.copy()
                cubieb.remove(cube)
                for cubeb in cubieb:
                    if  candidate[1] in  cubeb:
                        cubiec = cubieb.copy()
                        cubiec.remove(cubeb)
                        for cubec in cubiec:
                            if candidate[2] in cubec:
                                p = True          
    if not p:
        break
    else:
        count +=1

print(count)