def mul(lis, fac):
    lis = list(lis)
    for i in range(len(lis)):
        lis[i] *= fac
    return lis
listt = [1,2,3]
factor = 2
print(mul(listt, factor))
print(listt)