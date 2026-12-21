#Treansfer conditions 

# syntax:
# for item in iterable:
#        if condition:
#               break


# for i in range(10):
#     if i == 5:
#         break
#     print(i)
# print(f"last iteration {i}")



# phone_numbers = [1234567890,
#                  1234567891,
#                  1234567892,
#                  1234567893,
#                  1234567894,
#                  1234567895,
#                  1234567896,
#                  1234567897,
#                  1234567898,
#                  1234567899]
# search_number = int(input("enter the number"))
# for i in phone_numbers:
#     if i == search_number:
#         print(f"phone number found")
#         print(f"{search_number}")
#         break
#     print(f"last iteration{i}")



# # #continue statement
# # syntax:
# # for iten in iterable:
# #     if condition:
# #     continue
# # code here will be the skipped if the condition is met


# # for i in range(10):
# #     if i == 6:
# #         continue
# #     print(i)

# # print(f"last iteration")

# # product_list = ["ok","ok","ok","defect","ok","ok"]
# # for i in product_list:
# #     if i == "defect":
# #         continue
# #     print(i)


# # # if condition:
# # #     block of code to be executed  

# # num_1 = 10
# # if num_1>= 5:
# #     pass
# # print(num_1)
# # print(f"last iteration {num_1}")

# # # for item in seq:
# # #     block of code to be executed

# for i in range(10):
#     pass
# print(i)


# # **Problem 1: Using `break` in a For Loop**


# # Write a Python program that takes a list of numbers as input `
# # numbers = [25, 30, 20, 40, 15, 25]` and prints the sum of the numbers.
# #  However, if the sum exceeds 100, stop adding numbers and print "Sum exceeded 100".


# numbers = [25, 30, 20, 40, 15, 25]
# sum = 0
# for i in numbers:
#     sum+=i
#     if sum >100:
#         break
# print(f"sum exceed 100")
# print(f"{sum}")
# print(i)



# numbers = [25, 30, 20, 40, 15, 25]
# sum = 0
# for i in numbers:
#     sum +=i
#     if sum>120:        
#         break
# print("sum exceed 120")
# print(f"{sum}")
# print(i)

# #LIST
# sample_list = []
# print(sample_list)
# print(type(sample_list))

# sample_list_2 = [36,5.7,"pythonlife",[1,2,3],2,2,22,2]
# print(sample_list_2)
# print(type(sample_list_2))

# my_list = [10,20,30,40,50]
# Syntax
# # seq[indexvalue]

# my_list = [10,20,30,40,50]
# print(my_list[2])
# print(my_list[-3])
# print(my_list[4])
# print(my_list[-1])


# my_list = [10,20,30,40,50,60,70,80,]
# print(my_list[0:8:])
# print(my_list[::])


# my_list = [10,20,30,40,50,60,70,80,]
# print(my_list[2:5])
# print(my_list[-6:-3])#30 40 50
# print(my_list[5:])#60 70 80
# print(my_list[-3:])#60 70 80
# print(my_list[0:4])#10 20 30 40
# print(my_list[-8:-4])#10 20 30 40



my_list = [10, 20, 30, 40, 50, 60, 70, 80]
print(my_list[::-1])

my_list = [10, 20, 30, 40, 50, 60, 70, 80]
print(my_list[6:3:-1])
print(my_list[-2:-5:-1])
print(my_list[3::-1])
print(my_list[-5:-9:-1])
print(my_list[4:2:-1])
print(my_list[-4:-6:-1])



matrix = [[1,2,3],[4,5,6],[7,8,9]]
print(matrix[1][2])
print(matrix[0][2])
print(matrix[2][2])
print(matrix[2][0])
print(matrix[0][1])