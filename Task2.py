#Some methods in list
lis = [1,2,3,4]
lis2 = ['a','b','c']
lis.insert(3, 9)
print(lis)
if 9 in lis:
    lis.remove(9)
    print(lis)
lis.pop()
print(lis)
print(lis+lis2)
print(lis2+lis)
print(lis2*3)
print([0]*10)
print(is lis == lis2)