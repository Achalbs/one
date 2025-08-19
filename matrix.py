import numpy as np

A=np.array([[1,2],[3,4]])
B=np.array([[5,6],[7,8]])
print("Matrix A:\n",A)
print("Matrix B:\n",B)

mat_mul=np.matmul(A,B)
print("\nMatrix multiplication(A*B:\n)",mat_mul)

print("\nTranspose of A:\n",A.T)

det_A=np.linalg.det(A)
print("\n Determinant of A:",det_A)
