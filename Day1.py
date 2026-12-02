# Python variables store values such as integers, strings, floats, and booleans.
# A program can reference and manipulate these values.
# Data Types & Arthematic operators

# Strings
first_name ="Jaideep"
food="pongal"
email="malluvalasajaideep@gmail.com"


# Integer
age = 20
quantity = 1

# Float
weight = 87.54
height = 5.9
price =19.99

# Boolean
is_student = True
is_employed = False

# f-string formatting
print(f"My name is {first_name}, I am {age} years old, and  my height and weight is {height}feet ,{weight} kg.")

# .format() method
print("My favourite dish is{}".format(food))

#normal 
print ("the price of the item is", price)

#Type_Casting
name = "Blitzwing"
age =20
cgpa = 6.39
is_Student =True

# In Order to check the type of variable 
print(type(name))
print(type(age))
print(type(cgpa))       
print(type(is_Student))

#it converts the variable into Specific type
print("Before type casting")
print (cgpa)
print(type(cgpa)) 
print("After type casting")  
cgpa=int(cgpa)
print(type(cgpa)) 

#input () = A function that prompts the user to Enter data

name=input("What is your name: ")
age=input("What is your age: ")
# while your taking input from user, it is always a string, so we need to convert it to int or float if needed.
age=int(age)
age= age+1
print(f"Hello {name}, you are {age} years old.")


friends = 10

# Addition
friends = friends + 1
friends += 1

# Subtraction
friends = friends - 2
friends -= 2

# Multiplication
friends = friends * 3
friends *= 3

# Division
friends = friends / 2
friends /= 2

# Exponentiation
friends = friends ** 2
friends **= 2

#Reminder
friends = friends % 3           
friends %= 3

