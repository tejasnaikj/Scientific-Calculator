from tkinter import *
import math
import sympy as sp
m=Tk()
m.title("SCIENTIFIC CALCULATOR")
m.config(bg="dodgerblue")

def c1():
    ex=myentry.get()
    ex=ex[0:len(ex)-1]
    myentry.delete(0,END)
    myentry.insert(0,ex)

def c2(v):
    a=myentry.get()
    myentry.delete(0,END)
    myentry.insert(0,a+v)
    
def c3(c):
    a=myentry.get()
    if(c=="sinh"):
        myentry.delete(0,END)
        a=math.sinh(eval(a))
        myentry.insert(0,a)
        
    elif(c=="cosh"):
        myentry.delete(0,END)
        a=math.cosh(eval(a))
        myentry.insert(0,a)
        
    else:
        myentry.delete(0,END)
        a=math.tanh(eval(a))
        myentry.insert(0,a)
        
    
def c4():

    a=myentry.get()
    myentry.delete(0,END)
    a=math.sin(eval(a))
    myentry.insert(0,a)
    
def c7():
 
    a=myentry.get()
    myentry.delete(0,END)
    a=math.cos(eval(a))
    myentry.insert(0,a)
    
def c8():
 
    a=myentry.get()
    myentry.delete(0,END)
    a=math.tan(eval(a))
    myentry.insert(0,a)
    
def c5():
    a=myentry.get()
    b=eval(a)
    c=b*(180/math.pi)
    myentry.delete(0,END)
    myentry.insert(0,c)
    
def c6():
    a=myentry.get()
    b=eval(a)
    c=b*(math.pi/180)
    myentry.delete(0,END)
    myentry.insert(0,c)

def c9():
    myentry.insert(END,")")
    
def c10():
    myentry.insert(END,"(")
    
def c11():
    a=myentry.get()
    f=math.factorial(eval(a))
    myentry.delete(0,END)
    myentry.insert(0,f)
    
def c12():
    a=myentry.get()
    b=eval(a)
    i=1/b
    myentry.delete(0,END)
    myentry.insert(0,i)
    
def ci():
     myentry.delete(0,END)
        
def c14():
    myentry.delete(0,END)    
    myentry.insert(0,round(math.pi,5))

def c15():
    a=myentry.get()
    myentry.delete(0,END)
    s=math.sqrt(eval(a))
    myentry.insert(0,s)
    
def c16():
    a=myentry.get()
    s=eval(a)**3
    myentry.delete(0,END)
    myentry.insert(0,s)
    
def c17():
    a=myentry.get()
    s=eval(a)**2
    myentry.delete(0,END)
    myentry.insert(0,s)
    
def c18():
    a=myentry.get()
    s=eval(a)**(1/3)
    myentry.delete(0,END)
    myentry.insert(0,s)
    
def c19(v):
    a=myentry.get()
    if(v=="log"):
        myentry.delete(0,END)
        l=math.log10(eval(a))
        myentry.insert(0,l)
        
    elif(v=="ln"):
        myentry.delete(0,END)
        l=math.log(eval(a))
        myentry.insert(0,l)
        
    else:
        myentry.delete(0,END)
        l=math.e**eval(a)
        myentry.insert(0,l)
        
def c20(o):
    a=myentry.get()
    if(o=="+"):
        myentry.insert(END,"+")
    elif(o=="-"):
        myentry.insert(END,"-")
    elif(o=="x"):
        myentry.insert(END,"*")
    elif(o=="÷"):
        myentry.insert(END,"/")
    else:
        myentry.insert(END,"%")
        
def c21():
    a=myentry.get()
    ans=eval(a)
    myentry.delete(0,END)
    myentry.insert(0,ans)
    
def c22():
    myentry.insert(END,"**")
def c25():
    myentry.insert(END,"*10**")
    
def c24(v):
    a=myentry.get()
    if(v=="pol"):
        l=a.split(",")
        a1=eval(l[0])
        a2=eval(l[1])
        s=a1**2+a2**2
        r=round(math.sqrt(s),3)
        t=round(math.atan(a2/a1),3)
        t=round(t*(180/math.pi),5)
        d=(r,"∠",t)
        myentry.delete(0,END)
        myentry.insert(0,d)
        
    else:
        l=a.split(",")
        a1=eval(l[0])
        a2=eval(l[1])
        u=round(a1*math.cos(math.radians(a2)),3)
        v=round(a1*math.sin(math.radians(a2)),3)
        d=(u,"+","i",v)
        myentry.delete(0,END)
        myentry.insert(0,d)

def c23():
    myentry.insert(END,",")
    
def c26(r):
    a=myentry.get()
    if(r=="asin"):
        s=math.asin(eval(a))
        myentry.delete(0,END)
        myentry.insert(0,s)
    elif(r=="acos"):
        s=math.acos(eval(a))
        myentry.delete(0,END)
        myentry.insert(0,s)
    else:
        s=math.atan(eval(a))
        myentry.delete(0,END)
        myentry.insert(0,s)
        
def c27():
    myentry.insert(END,".")
    
def c30(d):
    if(d=="sin"):
        myentry.insert(END,"sin(x)")
    elif(d=="cos"):
        myentry.insert(END,"cos(x)")
    else:
        myentry.insert(END,"tan(x)")
    
    
def c28():
    a=myentry.get()
    x=sp.Symbol("x")
    i=sp.integrate(a,x)
    myentry.delete(0,END)
    myentry.insert(0,i)
    
def c29():
    a=myentry.get()
    x=sp.Symbol("x")
    i=sp.diff(a,x)
    myentry.delete(0,END)
    myentry.insert(0,i)
    
def c32():
    myentry.insert(END,"x")
    
def c33():
    a=myentry.get()
    x=sp.Symbol("x")
    l=a.split(",")
    a1=l[0]
    a2=l[1]
    a3=l[2]
    i=sp.integrate(a1,(x,a3,a2))
    myentry.delete(0,END)
    myentry.insert(0,i)
    
def c34(v):
    if(v=="cosec"):
        myentry.insert(END,"cosec(x)")
    elif(v=="sec"):
        myentry.insert(END,"sec(x)")
    else:
        myentry.insert(END,"cot(x)")



def c31():
    root=Tk()
    def c0(d):
        if(d=="atan"):
            myentry.insert(END,"atan(x)")
        elif(d=="acos"):
            myentry.insert(END,"acos(x)")
        elif(d=="asin"):
            myentry.insert(END,"asin(x)")
        elif(d=="acosec"):
            myentry.insert(END,"acosec(x)")
        elif(d=="asec"):
            myentry.insert(END,"asec(x)")
        else:
            myentry.insert(END,"acot(x)")
            
            
    a4=Button(root,text="atan",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="atan":c0(d))
    a4.grid(row=1,column=0)
    a5=Button(root,text="acos",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="acos":c0(d))
    a5.grid(row=1,column=1)
    a6=Button(root,text="asin",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="asin":c0(d))
    a6.grid(row=1,column=2)
    a7=Button(root,text="acosec",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="acosec":c0(d))
    a7.grid(row=2,column=0)
    a8=Button(root,text="asec",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="asec":c0(d))
    a8.grid(row=2,column=1)
    a9=Button(root,text="acot",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="acot":c0(d))
    a9.grid(row=2,column=2)
    
    
    root.mainloop()
    
        

l1=Label(m,text="STS CALCULATOR",font=("algerian",40,'underline'),bg="dodgerblue",fg="maroon")
l1.grid(row=0,column=0,columnspan=10)
myentry=Entry(m,font=("ariel",40,"bold"),width=29,bg='darkblue',fg="azure",relief=SUNKEN)
myentry.grid(row=1,column=0,columnspan=10)



b1=Button(m,text="0",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="0":c2(v))
b1.grid(row=7,column=0)
b2=Button(m,text="1",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="1":c2(v))
b2.grid(row=6,column=0)
b3=Button(m,text="2",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="2":c2(v))
b3.grid(row=6,column=1)
b4=Button(m,text="3",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="3":c2(v))
b4.grid(row=6,column=2)
b5=Button(m,text="4",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="4":c2(v))
b5.grid(row=5,column=0)
b6=Button(m,text="5",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="5":c2(v))
b6.grid(row=5,column=1)
b7=Button(m,text="6",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="6":c2(v))
b7.grid(row=5,column=2)
b8=Button(m,text="7",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="7":c2(v))
b8.grid(row=4,column=0)
b9=Button(m,text="8",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="8":c2(v))
b9.grid(row=4,column=1)
b10=Button(m,text="9",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=lambda v="9":c2(v))
b10.grid(row=4,column=2)


b11=Button(m,text=".",font=("ariel",18,"bold"),width=5,height=2,bg='purple',fg='white',command=c27)
b11.grid(row=7,column=1)
b12=Button(m,text=",",font=("ariel",18,"bold"),width=5,height=2,bg='purple',command=c23)
b12.grid(row=7,column=2)

b13=Button(m,text="Del",font=("ariel",18,"bold"),width=5,height=2,bg='peachpuff',fg="darkblue",command=c1)
b13.grid(row=4,column=3)
b14=Button(m,text="C",font=("ariel",18,"bold"),width=5,height=2,command=ci,bg='peachpuff',fg="darkblue")
b14.grid(row=4,column=4)

b15=Button(m,text="x",font=("ariel",18,"bold"),width=5,height=2,bg="magenta",command=lambda o="x":c20(o))
b15.grid(row=5,column=3)
b16=Button(m,text="÷",font=("ariel",18,"bold"),width=5,height=2,bg="magenta",command=lambda o="÷":c20(o))
b16.grid(row=5,column=4)
b17=Button(m,text="+",font=("ariel",18,"bold"),width=5,height=2,bg="magenta",command=lambda o="+":c20(o))
b17.grid(row=6,column=3)
b18=Button(m,text="-",font=("ariel",18,"bold"),width=5,height=2,bg="magenta",command=lambda o="-":c20(o))
b18.grid(row=6,column=4)
b19=Button(m,text="=",font=("ariel",18,"bold"),width=5,height=2,bg="blue",fg="yellow",command=c21)
b19.grid(row=7,column=4)
b20=Button(m,text="%",font=("ariel",18,"bold"),width=5,height=2,bg="magenta",command=lambda o="%":c20(o))
b20.grid(row=7,column=3)


b21=Button(m,text="sin",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c4)
b21.grid(row=2,column=2)
b22=Button(m,text="cos",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c7)
b22.grid(row=2,column=3)
b23=Button(m,text="tan",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c8)
b23.grid(row=2,column=4)
b23=Button(m,text="sinh",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda c="sinh":c3(c))
b23.grid(row=3,column=2)
b23=Button(m,text="cosh",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda c="cosh":c3(c))
b23.grid(row=3,column=3)
b23=Button(m,text="tanh",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda c="tanh":c3(c))
b23.grid(row=3,column=4)


b24=Button(m,text=")",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c9)
b24.grid(row=3,column=1)
b25=Button(m,text="deg",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c5)
b25.grid(row=2,column=0)
b26=Button(m,text="rad",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c6)
b26.grid(row=2,column=1)
b27=Button(m,text="(",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c10)
b27.grid(row=3,column=0)
b28=Button(m,text="asin",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda r="asin":c26(r))
b28.grid(row=2,column=5)
b29=Button(m,text="x\u02b8",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c22)
b29.grid(row=3,column=5)
b30=Button(m,text="x\u00B3",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c16)
b30.grid(row=4,column=5)
b31=Button(m,text="x\u00B2",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c17)
b31.grid(row=5,column=5)
b32=Button(m,text=chr(8731),font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c18)
b32.grid(row=6,column=5)
b33=Button(m,text="√",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c15)
b33.grid(row=7,column=5)
b34=Button(m,text="x!",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c11)
b34.grid(row=3,column=6)
b35=Button(m,text="x-1",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c12)
b35.grid(row=4,column=6)
b36=Button(m,text="ln",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="ln":c19(v))
b36.grid(row=5,column=6)
b37=Button(m,text="acos",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda r="acos":c26(r))
b37.grid(row=2,column=6)
b38=Button(m,text="atan",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda r="atan":c26(r))
b38.grid(row=2,column=7)
b39=Button(m,text="pol",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="pol":c24(v))
b39.grid(row=3,column=7)
b40=Button(m,text="log",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="log":c19(v))
b40.grid(row=5,column=7)
b41=Button(m,text="x",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c32)
b41.grid(row=7,column=7)
b42=Button(m,text="π",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c14)
b42.grid(row=7,column=6)
b43=Button(m,text="e",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="e":c19(v))
b43.grid(row=6,column=6)
b44=Button(m,text="rect",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="rect":c24(v))
b44.grid(row=4,column=7)
b45=Button(m,text="10\u02b8",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c25)
b45.grid(row=6,column=7)
b46=Button(m,text="∫f(x)",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c28)
b46.grid(row=3,column=8)
b47=Button(m,text="D(x)",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c29)
b47.grid(row=2,column=8)         
b48=Button(m,text="dtan",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="tan":c30(d))
b48.grid(row=4,column=8)
b49=Button(m,text="dcos",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="cos":c30(d))
b49.grid(row=5,column=8)         
b50=Button(m,text="dsin",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda d="sin":c30(d))
b50.grid(row=6,column=8)
b51=Button(m,text="trig",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c31)
b51.grid(row=7,column=8)
b52=Button(m,text="df ∫f(x)",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=c33)
b52.grid(row=3,column=9)
b53=Button(m,text="dcosec",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="cosec":c34(v))
b53.grid(row=4,column=9)
b54=Button(m,text="dsec",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="sec":c34(v))
b54.grid(row=5,column=9)
b55=Button(m,text="dcot",font=("ariel",18,"bold"),width=5,height=2,bg='cyan',command=lambda v="cot":c34(v))
b55.grid(row=6,column=9)
b56=Button(m,text="* * *",font=("ariel",18,"bold"),width=5,height=2,bg='cyan')
b56.grid(row=2,column=9)
b57=Button(m,text="* * *",font=("ariel",18,"bold"),width=5,height=2,bg='cyan')
b57.grid(row=7,column=9)

m.mainloop()
