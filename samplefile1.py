#What is 7 power to 4
print(7**4)

#String related operations
s = "Hi there sam!"
print(s)
print(type (s))
print(s.split())
S = 'Hi there!'
print(type(S))
print(S.split())

#Use .format() method 
planet = "Earth"
diameter = 127242
print("The diameter of {} is {} kilometers" .format(planet,diameter)) # .format method 
print(f"The diameter of {planet} is {diameter} kilometers")#fstring

#given this nested list use indexing to grab the word "hello"
lst = [1,2,[3,4],[5,[100,200,['hello']],23,11],1,7]
print(lst [3][1][2][0])
print(lst [3][1][1])

#given this nest dictionary to grab the word "hello"
d = {'k1':[1,2,3,{'tricky':['oh','man','inception',{'target':[1,2,3,'hello']}]}]}
print(d ['k1'][3]['tricky'][3]['target'][3])

#Main differnce between tuple and list 
my_list = [1,2,3]
my_tuple = (1,2,3)
print(my_list)
print(my_tuple)

#create a function that grabs the email website domain from string in the form:
def domainGet(email):
   return email.split('@')[-1]
print(domainGet('user@domain.in'))

#create a basic function that returns True if the word 'dog' is contained in the input string.dont worry about edge cases like punctation being attached to the word dog,but do account for capitalization 
def findDog(st):
 return 'dog' in st.lower().split()
print (findDog('is there a dog here'))

#create a function that counts the number of times the word dog occurs in a string.again ignore edge cases
def countDog(st):
 count = 0
 for word in st.lower().split():
    if word == 'dog':
         count += 1
 return count
print(countDog('is there are any dog in the dog area'))

#Use lambda expression and the filter() function to filter out the words from a list that start with letter s.
seq = ['soup','dog','salad','cat','green','sea']
a = list(filter(lambda word : word[0] == 's',seq))
print(a)

#you are driving a little to fast and a police officer stops you.write a function to return one of 3 possible results:"No ticket","small ticket" or "big ticket".If you speed is 60 or less the result is "No Ticket". if speed is between 61 and 80 inclusive , the result is "Small ticket".If your speed is 80 or more the result is "big Ticket".Unless it is your birthday(encoded as a boolean value in the parameters of the function)- on your bday your speed can be 5 higher in all cases
def caught_speeding (speed):
   if speed <=60:
     return "No ticket"
   if 61<=speed<=80:
       return "small ticket"
   if speed >= 80:
     return "big ticket"
print(caught_speeding(67))

#tuple list ditionary functional programming one program on lazy execution 
#oops concept