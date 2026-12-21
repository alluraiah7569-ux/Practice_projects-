# ####SETS IN PYTHON ########

# sample = {1,2,}
# print(sample)
# print(type(sample))




# sample_2 = set()
# print(sample_2)
# print(type(sample_2))


# sample_3 = {"pythonlife","python",756.55,(1,2,3,5),59216544,2,1,2,2,2,}
# print(sample_3)

# sample_4 = {10,20,30,40,"pythonlife"}
# sample_4.add("python")
# print(sample_4)

# sample_4 = {10,20,30,40,"pythonlife"}
# sample_4.clear()
# print(sample_4)

# sample_4 = {10,20,30,40,"pythonlife"}
# sample_5 = {1,2,3,4,"pythonlife"}
# sample_4.update(sample_5)
# print(sample_4)

# sample_4 = {10,20,30,40,"pythonlife"}
# sample = sample_4.copy()
# sample.add("python")
# print(sample)
# print(sample_4)

sample_4 = {10,20,30,40,"pythonlife"}
obj = sample_4.pop()
print(f"lucky winner {obj}")

sample_4 = {10,20,30,40,"pythonlife"}
sample_4.remove("pythonlife")
print(sample_4)
