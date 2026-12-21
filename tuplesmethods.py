# # #TUPLES IN PYTHON

# # tuple_1 = ()
# # print(tuple_1)
# # print(type(tuple_1))

# # tuple_2 = (1,2,3,True,5.7,"pythonlife",(1,2,3,),2,2,2,2)
# # print(tuple_2)
# # print(type(tuple_2))

# # tuple_3 = ()
# # print(tuple_3)
# # print(type(tuple_3))

# # a = 1,2,3,5,5.8,True,"pythonlife"
# # print(a)

# # #var = value
# # a = 1
# # print(a)

# # a=b=c=d = 1
# # print(a)
# # print(b)
# # print(c)
# # print(d)

# # a,b,c,d = 1,2,3,4
# # print(a)
# # print(b)
# # print(c)
# # print(d)

# # #swappint of two variables 
# # a = 10 
# # b = 20
# # a,b = b,a
# # print(a)
# # print(b)


# # person_info = ('John',30,'Male')
# # sample= len(person_info)
# # print(sample)


# # sample = (5,"pythonlife",True,[1,2,3,4],5.7)
# # print(sample[0])
# # print(sample[-2])
# # print(sample[:])
# # print(sample[::-1])
# # print(sample.intex("pythonlife"))


# numbers = (1, 2, 3, 1, 4, 1)
# count_of_ones = numbers.count("pythonlife")
# print(count_of_ones)


# tuple_1 = (1,2,3)
# tuple_2 = ('a', 'b',"c")
# obj = tuple+tuple_2
# print(obj)

# tuple_1 = (1,2,3)
# print(tuple_1*10)

# fruits  =('apple', 'banana', 'orange')
# is_apple_present = 'apple' in fruits
# print(is_apple_present)

sample = (1,2,3,4,5)
print(all(sample))

sample_2 = ()
print(all(sample_2))

# Write a Python program to generate a bill for a supermarket purchase.
#  The program should store the items and their prices in a list of tuples.
#  It should then iterate over this list to print out each item along with its price.
#  Finally, calculate and print the total cost of all the items

#Item            price
#---------------------
# Apple            99.00
# Banana           99.00
# Milk             49.00
# #----------------------
#Total            247.00

items = [("Bat", 3000), ("Ball", 300), ("Stums" , 49)]
total = 0
print(f"items\tprice")
print("-"*20)
for i, j in items:
    print(f"{i}\t{j}")
    total+=j
print("-"*20)
print(f"Total\t{total}")

