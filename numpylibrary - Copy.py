# Numpy is the fundamental python library that provide support for 1-d arrays (vector) and matrices along with implemented methematical functions.
#Numpy installation
#pip install numpy

mylist=[1,2,3]
print(mylist)
type(mylist)

#Numpy is the fundamental python library that provide support for 1-d arrays (vector) and matrices along with implemented methematical functions.
# why numpy?
#nd array optimization library. 
#Drawback : only numerical data can be stored in list. can only access numerical data.
#when categorical data arrives, we need to use pandas library.
import numpy as np
myNplist = np.array(mylist)
myNplist                            #directly print the array without using print statement
print(type(myNplist)) #to check the type of numpy array

#nested list or 2D list
sample_list_of_list=([[1,2,3],[4,5,6,],[7,8,9]])
print(type(sample_list_of_list))
sample_matrix=np.array(sample_list_of_list)
sample_list_of_list

print(type(sample_matrix))

#directly create an array 
print(np.arange(2,20,3))

#arange function used to directly create an array using syntax arrayname = np,arange(start,stop,seperate)
a=np.arange(25)
print(a)

#reshape function is used to change dimension of arrayb
print(a.reshape(5,5))

#zeros function is used to returns a new array of given shape and type filled with zeros
print(np.zeros(2))
print(np.zeros((2,3)))
print(np.zeros((2,3,4)))

#ones function is used to returns a new array of given shape and type filled with ones
print(np.ones(5))
print(np.ones((5,6)))

#linspace function returns evenly space numbers over a specified interval np.linspace(start,end,number of numbers)
print(np.linspace(0,5,10))

#eye function - returns 2D arrays with 1's on diagonal and 0's elsewhere (identity matrix)
print(np.eye(3))
print(np.eye(5,4))

#random.rand function is used to generate random values uniformly distributed between 0 and 1 with given shape 
print(np.random.rand(4))
print(np.random.rand(3,4))

#random.randn function jused to generate standard normal distribution center around 0
print(np.random.randn(3,4))
b=np.random.randn(3,4)
print(b)

#shape function is used to returns the shape of array
print(b.shape)

#dtype function is used to return the type 
print(b.dtype)

#random_arr function used to generate the random integer
random_arr=np.random.randint(10,50,5)
print(random_arr)
 
#random_arr.max function used to return themax value between the random integer
print(random_arr.max())

#define the type of single tuple
mytuple=(1,)    #with comma(,) the type is tuple
print(type(mytuple))
mytuple=(1)   #without comma(,) the type is integer
print(type(mytuple))

#argmin function is used to return minimum index value
print(random_arr.argmin())

import numpy as np
sample_arr= np.arange(1,11)
print(sample_arr)

print(sample_arr[3:])

print(sample_arr[0:4])

sample_mat=np.array([[1,2,3],[4,5,6],[6,7,8]])
print(sample_mat)

print(sample_mat[0])
print(sample_mat[1:2])
print(sample_mat[:2,:1])
print(sample_mat[1,1:])
print(sample_mat[0:5])

sample_mat[0:3] = 400
print(sample_mat)

print(id(sample_mat))

print(id(sample_arr[0:5]))
slice_of_sample_arr = sample_arr[0:5]
s=slice_of_sample_arr
print(id(slice_of_sample_arr))
print(id(sample_arr))
print(id(s))


slice_of_sample_arr[:]=100
print(slice_of_sample_arr)

print(sample_arr)

sample_arr_copy=sample_arr.copy()
print(sample_arr_copy)

sample_arr_copy[:]=300
print(sample_arr_copy)

print(sample_arr)

arr=np.arange(1,11)
print(arr)

boolean_arr=arr>5
print(boolean_arr)
print(type(boolean_arr))


a=np.arange(1,10)
b=np.arange(11,20)
print(np.add(a,b))
print(np.subtract(a,b))
print(np.multiply(a,b))
print(np.divide(a,b))


arr_2d=np.arange(50).reshape(5,10)
print(arr_2d)

print(arr_2d[1:3,4:7])

a=np.arange(0,11)
print(a)
b=np.dot(0,100)
print(b)

#3d vector
a=np.array([1,2,3])
b=np.array([4,5,6])
c=np.cross(a,b)
print(c)

print(a/a)
print(1/a)

#defining polynomial using numpy

import numpy
coefficient = [12,3,4,5,10]
polynomialexp=numpy.poly1d(coefficient)
print('type of polynomial=',type(polynomialexp))
print('polynomial expression is=',polynomialexp)
print(polynomialexp)
x=2
result=polynomialexp(x)
print(result)

#transpose

import numpy as np
a=np.matrix(((10,20,30,40),(50,60,70,80)))
print("a:\n",a)
b=np.transpose(a)
print('transpose of (a): \n ',b)

#identity matrix

a=np.identity(10)
print(a)
print(type(a))

import numpy as np
a=np.matrix(((10,20,30,40),(50,60,70,80),(90,100,110,120),(2,3,4,5)))
b=np.hsplit(a,2)
print('a \n' , a)
print('b \n',b)
c=b[0]
d=b[1]
print('c \n',c)
print('d \n' ,b)
#e=np.vsplit


# arithmetic operations
# nimpy arrays
#array indexing and slicing
#array attributs
#creting arrays
#aggregation funtion
#broadcasting
#comman mathematical functions like mp.sin(),np.cos()







#implement bubblesort in python
#5 interview question on numpy




















 















