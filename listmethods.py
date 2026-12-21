# # # #LIST
# # # sample_list = []
# # # print(sample_list)
# # # print(type(sample_list))

# # # sample_list_2 = [36,5.7,"pythonlife",[1,2,3],2,2,22,2]
# # # # print(sample_list_2)
# # # # print(type(sample_list_2))

# # # # my_list = [10,20,30,40,50]
# # # # Syntax
# # # # # seq[indexvalue]

# # # # my_list = [10,20,30,40,50]
# # # # print(my_list[2])
# # # # print(my_list[-3])
# # # # print(my_list[4])
# # # # print(my_list[-1])


# # # # my_list = [10,20,30,40,50,60,70,80,]
# # # # print(my_list[0:8:])
# # # # print(my_list[::])


# # # # my_list = [10,20,30,40,50,60,70,80,]
# # # # print(my_list[2:5])
# # # # print(my_list[-6:-3])#30 40 50
# # # # print(my_list[5:])#60 70 80
# # # # print(my_list[-3:])#60 70 80
# # # # print(my_list[0:4])#10 20 30 40
# # # # print(my_list[-8:-4])#10 20 30 40



# # # my_list = [10, 20, 30, 40, 50, 60, 70, 80]
# # # print(my_list[::-1])

# # # my_list = [10, 20, 30, 40, 50, 60, 70, 80]
# # # print(my_list[6:3:-1])
# # # print(my_list[-2:-5:-1])
# # # print(my_list[3::-1])
# # # print(my_list[-5:-9:-1])
# # # print(my_list[4:2:-1])
# # # print(my_list[-4:-6:-1])



# # # matrix = [[1,2,3],[4,5,6],[7,8,9]]
# # # print(matrix[1][2])
# # # print(matrix[0][2])
# # # print(matrix[2][2])
# # # print(matrix[2][0])
# # # print(matrix[0][1])


# # ############################November 3/11/2026

# # #List Methods 

# # #APPEND
# # # numbers = [3,1,4,5,8,7,6,5,9,5,2,]
# # # #Syntax
# # # # .methodname(arguments)#arg-->values


# # # numbers = [3,1,4,5,8,7,6,5,9,5,2,]
# # # # numbers.append([1,2,3,4,])
# # # # print(numbers)

# # # # EXTEND

# # # numbers = [1,5,5,6,2,3,8,6,4,6,1,2,3]
# # # numbers.extend([1,2,3,4,])
# # # print(numbers)

# # # #COPY METHOD

# # # numbers = [1,5,6,4,2,7,8,9,4,5,6,2,3]
# # # sample = numbers.copy()
# # # sample.append("pythonlife")
# # # # print(sample)
# # # # print(numbers)

# # # allu = [15,5,6,9,8,7,2,3,]
# # # sample = allu.copy()
# # # sample.append("alluarjun")
# # # print(sample)
# # # print(allu)

# # # numbers = [1,4,5,6,8,9,5,1,5,5]
# # # numbers.clear()
# # # print(numbers)


# # # numbers = [1,4,5,8,6,8,4,2,1]
# # # print(numbers.count(8))

# # numbers = [1,4,5,6,4,5,6,5,55,66,55,6,5,66,5,6,5,6,6,5,66,]
# # print(numbers.index(4))


# # # numbers = [5,4,5,5,2,5,45,6,9,52,]
# # # ojb = numbers.pop(0)
# # # print(numbers)
# # # print(ojb*45)

# # # numbers = [5,4,21,55,55,552,21,154,5,55]
# # # numbers.insert(5,"alluraiah")
# # # print(numbers)


# # numbers = [1,2,3,4,5,6,7,8,9,10]
# # numbers.reverse()
# # print(numbers)


# # numbers = [1,2,3,4,5,6,7,8,9,10]
# # numbers.sort(reverse=True)
# # print(numbers)


# # #Syntax
# # # [expression for item in iterable]


# # numbers = [1,2,63,4,5,67,8,9,10,4,5,5,9,865,5,95,95,5,5,95,995,5,9,5,95,9,55,55,5,5,55,]
# # for i in numbers:
# #     result = i**2
# #     print(type(result))


# # numbers = [1,2,63,4,5,67,8,9,10,4,5,5,9,865,5,95,95,5,5,95,995,5,9,5,95,9,55,55,5,5,55,]
# # empty_list = []
# # for i in numbers:
# #     result = i**2
# #     empty_list.append(result)
# # print(empty_list)


# # #Syntax
# # # # [expression for item in iterable]
# # numbers = [1,2,63,4,5,67,8,9,10,4,5,5,9,865,5,95,95,5,5,95,995,5,9,5,95,9,55,55,5,5,55,]
# # result = [i**2 for i in numbers]
# # print(result)

# numbers = [1,2,63,4,5,67,8,9,10,4,5,5,9,865,5,95,95,5,5,95,995,5,9,5,95,9,55,55,5,5,55,]
# print([i**2 for i in numbers])


# # #[expression for item in iterable if conditions]
# # numbers = [1,2,63,4,5,67,8,9,10,4,5,5,9,865,5,95,95,5,5,95,995,5,9,5,95,9,55,55,5,5,55,]
# # for i in numbers:
# #     if i%2 ==0:
# #         print(i)


# # numbers = [1,2,63,4,5,67,8,9,10,4,5,5,9,865,5,95,95,5,5,95,995,5,9,5,95,9,55,55,5,5,55,]
# # empty_list= []
# # for i in numbers:
# # #     if i%2 ==0:
# # #         empty_list.append(i)
# # # print(empty_list)        


# # numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5,5,5,555,4,7,5,5,5,5,1,2,4,5,7,5,5,5,3,5,5,5,5]
# # result = [i for i in numbers if i%2==0]
# # print(result)


# # numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5,5,5,555,4,7,5,5,5,5,1,2,4,5,7,5,5,5,3,5,5,5,5]
# # numbers.remove(5)
# # print(numbers)


# numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5,5,5,555,4,7,5,5,5,5,1,2,4,5,7,5,5,5,3,5,5,5,5]
# for i in numbers:
#      if i == 5:
#          numbers.remove(i)
# print(numbers)



numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5,5,5,555,4,7,5,5,5,5,1,2,4,5,7,5,5,5,3,5,5,5,5]
empty_list = []
for i in numbers:
     if i!=5:
         empty_list.append(i)
print(empty_list)

# numbers = [3, 1, 4, 1, 5, 9, 2, 6, 5,5,5,555,4,7,5,5,5,5,1,2,4,5,7,5,5,5,3,5,5,5,5]
# print(len(numbers))


# list1 = [1, 2, 3, 4, 5]
# list2 = [4, 5, 6, 7, 8]
# # [4,5]
# empty_list = []
# for i in list1:
#     for j in list2:
#         if i == j:
#             empty_list.append(i)

# print(empty_list)




# original_list = [1, 2, 2, 3, 4, 4, 5]
# empty_list = []
# for i in original_list:
#     if i not in empty_list:
#         empty_list.append(i)
# print(empty_list)
