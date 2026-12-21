#FUNDAMENTALS DAY 1

#print --> it is used to display the information on the screen 
#syntax
#print(expression)
print(10+10)

#below code is used to perform addition operation
num_1 = 10
num_2 = 15
result = num_1 + num_2
print(result)

""""above code is used to perform addition operation
num_1 is a variable it contains a value 10
num_2 is a variable it contains a value 15
later. in text line performed addition operation by using + operator
result has been displayed by using print statement
(print function)

"""


#syntax
#variable = value
#which assigns value to the variable 
age  = 35
print(age)
print(id(age))

height = 5.7
print(height)
print(id(height))



_person_name = "kiran"
print(_person_name)


#1st_person = "kiran"
#print(1st_person_name)  #invalid


person_1_height = 5.7
print(person_1_height)



name = "vasu"
Name = "kiran"
NAME = "pythnlife"
print(name)
print(id(name))
print(Name)
print(id(Name))
print(NAME)
print(id(NAME))

edu_tech = "pythonlife"
print(edu_tech)

user_name = "vasu"
emp_id = 10

#person-age = 35
#print(person-age) #invalid


#variable cases
#thre arw 3 types of variable cases:
#1.camelCase
#2.snake_case
#3.pascalCase

#camelCase
studentName = "Kiran"
print(type(studentName))

#snake_case
student_name = "vasu"
print(student_name)

#pascalCase
studentCase = "pythonlife"
print(studentCase)


#integer (int)
#float
#string
#list
#tuple
#dictionary
#sets
#boolean

#INTEGER
roll_number = 1234
print(roll_number)
print(type(roll_number))


#FLOAT
height = -455656.889
print(height)
print(type(height))
weight = 65.00
print(weight)
print(type(weight))


#string is used to represent seq of characters, and store textual information
sentence = 'welcome to python life 7 o clock'
print(sentence)
print(type(sentence))


sentence_2 = "welcome to pythonlife 7 o' clock"
print(sentence_2)
print(type(sentence_2))

sentence_3 = """welcome to pythonlife "he said, "joinby 7 30 am
1.
2.
3.
4.
"""
print(sentence_3)
print(type(sentence_3))


#type conversion --> 1. implicit type conversion (automatic) 2.explicit type conversion (manual)

#int--> float
product_cost = 999
print(product_cost)
print(type(product_cost))
sample = float(product_cost)
print(sample)
print(type(sample))


#float -->int
height = 5.7
print(height)
print(type(height))
sample = int(height)
print(sample)
print(type(sample))

#string --> 
roll_number = "123"
print(roll_number)
print(type(roll_number))
sample = int(roll_number)
print(sample)
print(type(sample))

#num_1 = int(input("enter the number: "))
#num_2 = int(input("enter the number: "))
result = num_1 + num_2
#print(result)


first_name = "25"
last_name = "25"
print(first_name+last_name)

num_1 = 15
num_2 = 5.7
print(num_1+num_2)





################## Day two of fundamentals ############################


##lists:

# - A list is a mutable, ordered data type 
# - Elements can be of different data types 
# - Lists are defined using square brackets

sample_list = [35,5.9,"pythonlife",(1,2,3),[1,2,3,4,5.7],2,2,2,2,2,]
print(sample_list)
print(type(sample_list))

sample_list = [35,5.6, "pythonlife"]
print(sample_list)
print(id(sample_list))
sample_list.append("welcome to pythonlife")
print(sample_list)
print(id(sample_list))

#tuples
sample_tuple = (1,50.85,"pythonlife",[1,2,3,],(22.5,55,"pythonlife"),1,1,5,5,5)
print(sample_tuple)
print(type(sample_tuple))

#sets
sample_set = {"pythonlife",35,74.33,(47,55.22,"pythonlife"),44,2.8,}
print(sample_set)
print(type(sample_set))

#dictionary
sample_dict = {1:"vasu",2:"kiran",3:"pythonlife"}
print(sample_dict)
print(type(sample_dict))


user_data = {
    1:"vasu",
    2:"Allu",
    3:"Naveen",
    4:7.69,
    3:"Ramu Kiran"}
print(user_data)


#complex data type
'''in python, a complex data typr is used to represents complex numbers. 
A complex number consists of real part and an imaginary part, and it's written in the formula a + ij'''
num_1 = 5+10j
num_2 = 5+5j
result = num_1+num_2
print(result)
print(type(result))
print(num_1)
print(type(num_1))

#boolean ---> boolean values  (True / Fals)
sample_bool = True
print(sample_bool)
print(type(sample_bool))
sample = False
print(sample)
print(type(sample))



print(bool(0))
print(bool(1))


#int    = 123   immutable
#float  = 5.8
#str    = "Allu"  immutable
#list   = ["B.Tech",12,454.8]  Mutable
#tuple  = ("CDU",12,2.5)       iimutable
#sets   = {"3rd Year",12,2.8}  mutable
#dict   = {"1:Alluraiah,2:2225"}  mutable
#bool   = True / Fals
#comp   = a + ij

'''int    = 123   immutable
#float  = 5.8
#str    = "Allu"  immutable
#list   = ["B.Tech",12,454.8]  Mutable
#tuple  = ("CDU",12,2.5)       iimutable
#sets   = {"3rd Year",12,2.8}  mutable
#dict   = {"1:Alluraiah,2:2225"}  mutable
#bool   = True / Fals
#comp   = a + ij
'''