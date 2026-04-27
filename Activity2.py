dict_1 = {"codingal": 2, "python": 3, "programming": 4, "language": 2}
print("Original dictionary: "+ str(dict_1))

x = 2
result = 0

for key in dict_1:
    if dict_1[key] == x:
        result = result + 1

print("The number of keys with value 2 is:" + str(result))