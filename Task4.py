#Printing the first number greter than the target
listt = [ 20, 40, 50, 120, 15, 10]
target = 100
for i in range(len(listt)-1):
    if listt[i] > target:
        print(f'{listt[i]} is greater than {target} and it found at index {i}')
        break