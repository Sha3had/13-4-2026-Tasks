#How insert work
lis = ["Ali","Muna","Ahmed","Reem","Malak"]
lis.append('')
for i in range(len(lis)-1,1,-1):
    lis[i] = lis[i-1]
lis[1] = 'Raneem'
print(lis)    