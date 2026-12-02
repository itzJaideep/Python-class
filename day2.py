
# ________________________________Type conversion _________________________________________
print("Type conversion")
print("1. Implicit Type Conversion" )
n1= 2.4
n2=2
print("Data type of n1: ",type(n1))
print("Data type of n2: ",type(n2))
print("Data type of n3 alocated directly in this case we call it as  Implicit Type Conversion( n3= n1+n2 )")
n3=n1+n2
print(n3)
print("Data type of n3 is : ",type(n3))

print("------------------------------------------------------------------------------------------------------")
print("2. Explicit Type Conversion")
a,b=10,4
#a,b=10,4  c=a/b
c= a/b
print("Value ofthe variable c:" ,c)
print ("The data type of the variable c which is division of 2 integers is :",type(c))
print("now we are converting type of c to integer data type  (i.e it removes the decimal part)")
print((int(c)))


print("-------------------------------------------------------------------------------------------------------")
num =10
print("Type Conversion from INT to float,bool,string")
print(type(num), num)
float_val= float(num)
print("Now the data type of the variable num from int to float")
print(type(float_val),float_val)
str_val=str(num)
print("Now the data type of the variable num from int to string")
print(type(str_val),str_val)
bool_val= bool(num)
print("Now the data type of the variable num from int to bool")
print(type(bool_val),bool_val)

print("-------------------------------------------------------------------------------------------------------")

print("Type Conversion from Float to int,bool,string")
val=4.56
print (val)
int_val=int(val)
print("Now the data type of the variable num from float to int")
print(type(int_val),int_val)
stri_val=str(val)
print("Now the data type of the variable num from float to string")
print(type(stri_val),stri_val)
boole_val=bool(val)
print("Now the data type of the variable num from float to bool")
print(type(boole_val),boole_val)
print("-------------------------------------------------------------------------------------------------------")
print("S: Type Conversion from string to int, float,bool,list,tuple,set(<<<!!!integer type of string !!!>>>) ")
print ("Note: the conversion of str data type to int or float doesn't work when the given data is a string it only works for integer in string format")
s="45633"
y="Codegnan"
print(type(s))
print("Now the data type of the variable num from string to int")
s_int=int(s)
print(type(s_int),s_int)
print("Now the data type of the variable num from string to float")
s_float= float(s)
print(type(s_float),s_float)
print("Now the data type of the variable num from string to list(<<<integer and string type value for the variable>>>)")
s_list=list(s)
y_list=list(y)
print(type(s_list),s_list)
print(type(y_list),y_list)
print("Now the data type of the variable num from string to bool(<<<integer and string type value for the variable>>>)")
s_bool=bool(s)
y_bool=bool(y)
print(type(s_bool),s_bool)
print(type(y_bool),y_bool)
print("Now the data type of the variable num from string to tuple(<<<integer and string type value for the variable>>>)")
s_tuple=tuple(s)
y_tuple=tuple(y)
print(type(s_tuple),s_tuple)
print(type(y_tuple),y_tuple)
print("Now the data type of the variable num from string to set(<<<integer and string type value for the variable>>>)")
s_set=set(s)
y_set=set(y)
print(type(s_set),s_set)
print(type(y_set),y_set)
print("-------------------------------------------------------------------------------------------------------")

# ________________________________Formatting _________________________________________

name="Victor Werner von Doom"
age=40
place="Latveria"
print("The below version output formatting using comma")
print("I am",name,"My age is unknown, but my power is eternal.")
print("                 --------------                         ")
print("The below verion output farmatting using f-format")
print(f"That's {name}, alias The Doctor Doom. He may be in his {age}'s, but he's still the most dangerous man in {place}.")
print("-------------------------------------------------------------------------------------------------------")
