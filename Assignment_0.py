# Assignment_0
# Name= Roshan Yadav, roll no= 2311144

from Functionlib import *


# Answer of Question 1
h=oddsum(N=10) # Sum of odd numbers
f=fact(N=6) # Factorial
print(h)
print(f)


# Answer of Question 2
i=HPsum(b=1.25,c=1.5,N=15) # Sum of HP
g=GPsum(b=1.25,r=0.5,N=15) # Sum of GP
print(i)
print(g)



# Answer of Question 3
# Assigning values to A, B, C, D
A=read_matrix("asgn0_matA.txt")
B=read_matrix("asgn0_matB.txt")
C=read_matrix("asgn0_vecC.txt")
D=read_matrix("asgn0_vecD.txt")

# Performing matrix Multiplication
print(matmul(A,B))

# Performing dot product
print(dot_product(C,D))



# Answer of Question 4
# Assigning values to complex numbers
c1=Complexop(3,4)
c2=Complexop(1,2)
c3=Complexop()

print("c1 in a+ib form = ",c1.show())
print("c2 in a +ib form =",c2.show())
print("Adding c1 and c2 =",c3.add(c1,c2))
print("Subtracting c1 from c2 = ",c3.diff(c1,c2))
print("Product of c1 and c2 = ",c3.pro(c1,c2))
print("Modulus of c1= ",c1.mod())
print("Modulus of c2 = ",c2.mod())




