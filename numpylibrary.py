# Numpy is the fundamental python library that provide support for 1-d arrays (vector) and matrices along with implemented methematical functions.
#Numpy installation
#pip install numpy

mylist=[1,2,3] #create a list
print(mylist)
type(mylist)


import numpy as np
myNplist = np.array(mylist)
myNplist                            #directly print the array without using print statement
print(type(myNplist)) #to check the type of numpy array

#nested list or 2D list
sample_list_of_list=([[1,2,3],[4,5,6,],[7,8,9]])
print(type(sample_list_of_list))
sample_matrix=np,array(sample_list_of_list)
sample_list_of_list

print(type(sample_matrix))




