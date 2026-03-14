#deleted first commit
print("it me")

#add loop and try to commit
for i in range(1,12):
    print(i)

#fucntion of factory

def fac (a):
    if a==1:
        return 1
    else:
        return a* fac(a-1)
print(fac(5))