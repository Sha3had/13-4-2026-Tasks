#Creating Table
medals = [
    [0,3,0],
    [0,0,1],
    [0,0,1]
    ]
print(medals)
for i in medals:
    print (i)
    
for i in medals:
    for j in i:
        print (j,' ', end="")
    print()        
     
for i in range(len(medals)):
    for j in range(len(medals[i])):
        print (medals[i][j],' ', end="")
    print()   