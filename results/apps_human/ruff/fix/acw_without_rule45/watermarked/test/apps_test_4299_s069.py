d = dict.fromkeys("24579", 'hon')
d.update(dict.fromkeys("0168", 'pon'))
d.update({"3": 'bon'})
 
print(d[input()[-1]])
