def flips(a,b):
    flip=0
    while (a>0 or b>0):
        t1=(a&1)
        t2=(b&1)
        if (t1!=t2):
            flip+=1
        a>>=1
        b>>=1
    return flip

a,b=map(int,input().split())
print(flips(a,b))