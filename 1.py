class dunder:
    def __init__(self,a,b,c,d,e):
        self.a=a
        self.b=b
        self.c=c
        self.d=d
        self.e=e
    def __add__(self,other):
        x=self.a+other.a
        y=self.b+other.b
        z=self.c+other.c
        n=self.d+other.d
        m=self.e+other.e
        return dunder(x,y,z,n,m)
o=dunder(3,2,5,4,5)
o1=dunder(6,5,3,3,6)
o2=dunder(6,3,5,1,2)
o3=o+o1+o2
print((o3.a,o3.b,o3.c,o3.d,o3.e))
