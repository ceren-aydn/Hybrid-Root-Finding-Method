from numpy import*
f= lambda x: x**3-x-2
df=lambda x: 3*x**2-1
a,b=1,2
#Bisection 3 step

def bisection(f,a,b,tol=1e-6,maxit=100):
    fa=f(a)
    fb=f(b)
    fevals=2  #harcanan işlem sayısı

    if fa*fb>0:
        raise ValueError("No Sign Change")
    for k in range(3):
        c=(b+a)/2
        fc=f(c)
        fevals=+1
        if fa*fc<0:
            b=c
        else:
            a=c
        print(f"Step{k+1}\t MidPoint={c:.3f}")
    return fevals,c

def hybrid(f,df,a,b,tol=1e-8):
    total_fevals,x0_newton=bisection(f,a,b)
    print(f"Newton starting guess:{x0_newton:.3f}")

    x=x0_newton
    k_newton=0

    while True:
        fx=f(x)
        dfx=df(x)
        total_fevals=+2

        x_new=x-fx/dfx
        k_newton+=1
        print(f"Newton Steps:{k_newton}/t Newton Value:{x_new:.3f}")
        if abs(x_new-x)<tol:
            break
        x=x_new    
    return x_new,total_fevals

root, final_fevals=hybrid(f,df,a,b)
print(f"final root={root:.3f}\n final fevals={final_fevals}")






