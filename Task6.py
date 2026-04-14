#sum of each row, max sum
matrix = [[2,4,5,1],[3,2,9,6],[1,0,2,10]]
lis = list()
for i in range(len(matrix)):
    lis.append(sum(matrix[i]))
print(lis)
print(lis.index(max(lis)))