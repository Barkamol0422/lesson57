def a(b,size):
    c=0
    d=0
    power1=2**size
    for c in range(0, power1):
        for d in range(0,size):
            if((c & (1 << d))>0):
                print("{",b[d],"}", end=" ")
        print("")
size=int(input())
e=[]
for f in range(0,size):
    e.append(int(input()))
a(e,len(e))