#Syntax:
# if condition:
#      statement 1
#      statement 2
#      statement n

#age = 19
#if age>=18:#True
   #print(f"you are eligble to vote")
    #username = input("enter the username")
    #print(f"welcome {username}")


candidate_name = "Allu"
if candidate_name == "Allu":
    print(f"Your registration already completed")



# print("regardless statement")

# Syntax:
# if condition:
#     # code block to execute if condition is true
# else:
#     # code block to execute if condition is false

username = input("enter the username: ")
password = input("enter the password: ")
if username == "allu" and password == "all1@432":
    print(f"login success")
    print(f"welcome to {username}")
else:
    print(f"invalid login credentials.....")


username = input("enter the username: ")
password = input("enter the password: ")
if username == "allu" and password == "allu123":#False
    print(f"Login success")
    print(f"welcome {username}")
else:
    print(f"invalid login credentials....")



# Syntax:
# if condition-1:  
#      statement 1 
# elif condition-2:
#      stetement 2 
# elif condition-3:
#      stetement 3 
#      ...         
# else:            
#      statement


#DRADING SYSTEM

marks = int(input('enter the marks'))
if marks>= 90 and marks <= 100:
    print(f"you got A grade obtained marks {marks}")
elif marks >80 and marks <89:
    print(f"you got B grade obtained marks {marks}")
elif marks >= 70 and marks <= 79:
    print(f"you got C grade obtained marks {marks}")
elif marks >=35:
    print(f"you got pass obtaine marks {marks}")
elif marks <=34 and marks >0:
    print(f"failed....")
else:(f"invalid marks")


marks = int(input('enter the marks: '))
if marks>100 or marks<0:
   print(f"invalid marks")
elif marks>=90:
    print(f"you got A grade obtained marks {marks}")
elif marks>=80:     print(f"you got B grade obtained marks {marks}")
elif marks>=70:
    print(f"you got C grade obtained marks {marks}")
elif marks>=35:
    print(f"pass marks {marks}")
else:
    print(f"failed.............")

#Syntax:
# if condition1:#outer condition
#     # code block for condition1
#     if condition2:#inner condition
#         # code block for condition2
#     else:
#         # code block for condition2 being false
# else:
#     # code block for condition1 being false


username = input("enter the username: ")
password = input("enter the password: ")
if username == "allu" and password == "all123":
   print(f"Login success")
   print(f"welcome {username}")
else:
    print(f"invalid login credentials....")



username = input("enter the username: ")
password = input("enter the password: ")
if username == "jashwanth":
    if password == "jashwanth@123":
        print(f"login success")
        print(f"welcome {username}")
    else:
         print(f"invalid password...")
else:
    print(f"invalid username.....")


#Syntax:
# result = value_if_true if condition else value_if_false


num = int(input("enter the number: "))
if num%2==0:
    print(f"{num} is even")
else:
    print(f"not even")


num = int(input("enter the number: "))
result ="even number" if num%2==0 else "not even"
print(result)


num = int(input("enter the number: "))
print(f"{num} even") if num%2==0 else print(f"not even")



# Vowel Checker:
# Write a Python program that takes a character as input and checks whether it is a vowel or not. Use the if-else statement.

char = input("enter the character: ")
if char == "a" or char == "e" or char == "i" or char == "o" or char == "u":
     print("vowel")
else:
    print("not vowel")


char = input("enter the character: ")
vowels = ["a","e","i","o","u"]
if char in vowels:
     print(f"vowel")
else:
     print("not vowel")

char = input("enter the character: ")
vowels = "aeiouAEIOU"
if char in vowels:
     print(f"vowels")
else:
    print("not vowel")

num_1 = int(input())
num_2 = int(input())
opr = input("enter operator +-*/")
if opr == "+":
    print(num_1 + num_2)
elif opr =="-":
