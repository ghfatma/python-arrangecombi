from numpy import array
from pickle import dump,load

couple=dict(
    n=int,
    p=int,
    )

t=array([couple]*30)


def saisir():
    x=int(input("x="))
    while(x<2)or(x>30):
        x=int(input("x="))
    return(x)



def exist(t,i):
    j=0
    test=False
    while (j<=i-1)and(test==False):
        if(t[j]["n"]==t[i]["n"])and(t[j]["n"]==t[i]["n"]):
            test=True
        else:
            j=j+1
    return test
        

def remplirf1(f1,x):
    f1=open("couple.dat","wb")
    t[0]=dict()
    t[0]["n"]=int(input("n="))
    t[0]["p"]=int(input("p="))
    while(t[0]["p"]>t[0]["n"])or(t[0]["p"]<0):
        t[0]["n"]=int(input("n="))
        t[0]["p"]=int(input("p="))
    dump(t[0],f1)   
    for i in range(1,x):
        t[i]=dict()
        t[i]["n"]=int(input("n="))
        t[i]["p"]=int(input("p="))
        while(t[i]["p"]>t[i]["n"])or(t[i]["p"]<0)or(exist(t,i)):
            t[i]["n"]=int(input("n="))
            t[i]["p"]=int(input("p="))
        dump(t[i],f1)
    f1.close()
        
def fact(n):
    if n==0:
        return(1)
    else:
        return (n*fact(n-1))

def remplirf2(f2,f1,x):
    f1=open("couple.dat","rb")
    f2=open("arrgcom.txt","w")
    for i in range(x):
        t[i]=load(f1)
        n=t[i]["n"]
        p=t[i]["p"]
        a=fact(p)/fact(n-p)
        c=fact(n)/(fact(p)*fact(n-p))
        f2.write("Arrangement et Combinaison de "+str(n)+"/"+str(p)+" sont: "+"A="+str(a)+"  "+"C="+str(c)+"\n")
    f1.close()
    f2.close()
    
    
    
    
    
f1=open("couple.dat","wb")
f2=open("arrgcom.txt","w")
x=saisir()
remplirf1(f1,x)
remplirf2(f2,f1,x)

    
    
    
    
    
    
            
        
    
    
    
    
    