import numpy as np
# takes user input and arrange in matrix form
A=np.zeros((3,3))
for i in range(3):
  for j in range(3):
    while True:
        try:
            A[i][j]=float(input(f"enter value for A[{i}][{j}]: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            #prints the matrix according the input
print("\nMatrix A:")
print(A)
#calculation of determinant
det =np.linalg.det(A)
print(f"\nDeterminant of A:{det}")
#calculates the inverse of A if possible
if det !=0:
    A_inv=np.linalg.inv(A)
    print("\nInverse of A:")
    print(A_inv)
else:
        print("\nA is not invertible.")
        #claculation of A*A and A*A*A
        A_squared=np.dot(A,A)
        A_cubed=np.dot(A_squared,A)
        print("\nA*A:")
        print(A_squared)
        print("\nA*A*A:")
        print(A_cubed)
# Counts the number of value in A that are >= 10
count = 0
for i in range(3):
    for j in range(3):
        if A[i][j] >= 10:
            count += 1
# Prints the number of value in A that are >= 10
print(f"\nNumber of values in A that are >= 10: {count}")
            