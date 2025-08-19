import numpy as np
arr1=np.array([1,2,3,4,5])
arr2=np.array([6,7,8,9,10])
print("Array 1:",arr1)
print("Array 2:",arr2)

addition=arr1+arr2
print("\nElement wise addition:",addition)

multiplication=arr1*arr2
print("\nElement wise multiplication:",multiplication)

print("\nStatistics for Array 1:")
print("Mean:",np.mean(arr1))
print("variance",np.var(arr1))
print("standard deviation",np.std(arr1))

print("\nStatistics for Array 2:")
print("Mean:",np.mean(arr2))
print("variance",np.var(arr2))
print("standard deviation",np.std(arr2))
