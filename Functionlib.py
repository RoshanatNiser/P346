# Function File
# Name=Roshan Yadav, roll no= 2311144


import numpy as np
# To check if n is odd or not
def checkodd(n):
    if n==0:
        return False # 0 is even
    if n==2:
        return True # 2 is odd
    if n/2==0:
        return False # n is even
    else:
        return True # n is odd

# To calculate sum of N odd numbers
def oddsum(N=10):
    a=0
    L=[]
    for i in range(0,N):
        if checkodd(i):
                L.append(i)
                a=a+i
    return(f"First {N} odd numbers = {L}"
           + "\n" + 
           f"Sum of first {N} odd numbers = {a}"
          )

# To calculate factorial
def fact(N=6):
    a=1
    L=[1]
    for i in range(1,N+1):
        a=a*i
        L.append(a)
    return(f"Factorial of {N} = {a}") 

# To calculate sum of N terms of a GP of intial point b and commoon ratio r
def GPsum(b=1.25,r=0.5,N=15):
    L=[]
    L.append(b)
    for i in range(0,N-1):
        s=float(L[i])
        d=s*r
        L.append(d)
    sum=0
    for i in range(0,len(L)):
        sum=sum+L[i]
    return (f"sum of {N} terms of GP with initial point {b} and common ratio {r} = {sum}")

# To sum of the HP
def HPsum(b=1.25,c=1.5,N=15):
    L=[b]
    m=float(1/b)
    L.append(m)
    for i in range(1,N-1):
        s=1/(float(L[i])) + (1/c)
        L.append(s)
    sum=0
    for i in range(0,len(L)):
        sum=sum+L[i]
    return (f"sum of {N} terms of HP with initial point {b} and common ratio {c} = {sum}")


# For reading a matrix from a file
def read_matrix(filename):
    with open(filename,'r') as f:
        m=[]
        # Read each line and convert to a list of floats
        for line in f:
            row = [float(x) for x in line.split()]
            m.append(row)
    return m

# For matrix multiplication and vector dot product
def matmul(M,N):  
    print(1)
    P=[]
    for i in range(0,len(M)):
        R=[]
        for j in range(0,len(M[0])):
            for k in range(0,len(M[0])):
                a=float(M[i][k]) *float(N[j][k])
                R.append(a)
        P.append(R)
    return f"Matrix multiplication result = {P}"


# For vector dot product
def dot_product(M,N):
    P=0
    for i in range(0,len(M)):
        a=float(M[i]) * float(N[i])
        P=P+a
    return f"Dot product= {P}"


# To complex Number Operation 
class Complexop():
    def __init__(self,a=0,b=0):
        self.a=a  
        self.b=b
    # to show complex number in a+bi form
    def show(self):
        real=self.a
        imaginary=self.b
        return f"{real} + {imaginary}i"
    # adding c1 and c2 
    def add(self,c1,c2):
        a=c1.a + c2.a # sum of real part 
        b= c1.b + c2.b # sum of imaginary part
        p=Complexop(a,b)
        return p.show()
    # subtracting c1 and c2
    def diff(self,c1,c2):
        a=c1.a - c2.a # difference of real part 
        b= c1.b - c2.b # difference of imaginary part
        p=Complexop(a,b)
        return p.show() 
    # multiplying c1 and c2
    def pro(self,c1,c2): 
        a= (c1.a) * (c2.a) - (c1.b)*(c2.b) # real part of product
        b=(c1.a)*(c2.b) + (c1.b)*(c2.a) # imaginary part of product
        p=Complexop(a,b)
        return p.show()
    # modulus of complex number
    def mod(self):
        k= np.sqrt((self.a)**2+(self. b)**2)
        return k











    