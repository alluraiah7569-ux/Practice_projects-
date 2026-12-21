# # # operators  ----> symbols or keywoeds thst perform an operation one or more operators 
# # # aperand ----> value or variable acte upon by an operator to produce a resut 

# # (+) add operand
# #num_1 = int(input("enter the num_1"))
# #num_2 = int(input("enter the num_2"))
# # result = num_1 + num_2
# #print(result)

# #  (-) subtraction
# #num_1 = 10
# #num_2 = 5
# #result = num_1 - num_2
# #print(result)


# #  multiplication
# num_1 = 10
# num_2 = 5
# result = num_1 * num_2
# print(result)

# # *** (Exponentiation) : Raises the base ( left operand) to the power of the exponet right operand 

# num_1 =  6
# num_2 = 8 
# result = num_1 ** num_2
# print(result)


# # division 
# num_1 = 10 
# num_2 = 3
# result = num_1 / num_2
# print(result)

# # floor division //
# num_1 = 10 
# num_2 = 3
# result = num_1 // num_2
# print(result)


# # % ( modulus ) : Returns the remainder of the devision of left operand by the right operand 
# num_1 = 156565
# num_2 = 548
# result = num_1 % num_2
# print(result)

# a = 10
# b = 3

# addition = a + b
# subtraction = a - b
# multiplication = a * b
# division = a / b
# remainder = a % b
# floor_division = a // b
# exponentiation = a ** b

# print(addition, subtraction, multiplication, division,remainder, floor_division, exponentiation)


# # Assignment operators 
# num_1 = 10 
# num_1 += 5
# print(num_1) #eq --> num_1 + 5

# num_1 = 10
# num_2 -=5    #eq ---> num_1 -5
# print(num_1)


# #*=
# #/=
# #//=
# #%=

# # comparative operators
# product_cost_1 = 1000
# product_cost_2 = 1000
# print(product_cost_1 == product_cost_2)
# print(product_cost_1 != product_cost_2)
# print(product_cost_1 > product_cost_2)
# print(product_cost_1 >= product_cost_2)
# print(product_cost_1 < product_cost_2)
# print(product_cost_1 <= product_cost_2)


# #logical operators
# # user_name = "alluraiah"
# # password = "alluraiah@12"
# # print(user_name == "alluraih" and password == "alluraiah@1432")
# # print(user_name == "alluraih" or password == "alluraiah@1432")


# # Identity operators 
# sample =True
# print(not sample)

# # sample = False
# # print(not sample)

# sample = [1,2,3,4,"pythonlife"]
# print(id(sample))
# sample_2 = [1,2,3,4,"pythonlife"]
# print(id(sample_2))

# print(sample is sample_2)

# num_1 = 148489848
# print(id(num_1))
# num_2 = 148489848
# print(id(num_2))
# print(num_1 is num_2)

# sample = 3
# sample_1 = 3
# print(sample is sample_1)

# num_1 = 100 ** 1000
# print(id(num_1))
# num_2 = 100 ** 1000
# print(id(num_2))
# print(num_1 is not num_2)


# sentence = "welcome to pythonlife"
# print("v" not in sentence)

# stock = ["apple","banana","allu","sandeep"]
# print("rajesh" not in stock)


# product_cost = 10000
# discount = 10
# result = product_cost * (discount / 100)
# product_cost -= result   #pc = pc - r
# print(product_cost)
# print(f"discount given {discount}%\tfinal discount {result}/-ttotal cost after discount Rs{product_cost}/-")

# length = int(input("enter the length"))
# width = int(input("enter the width"))
# result = length * width
# print(f"length of rec {length} width of rec {width} result is {result}")