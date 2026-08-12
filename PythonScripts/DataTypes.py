# Assignment for DataTypes
from sqlalchemy.sql.operators import truediv

# Declare Variables
Str1 = "Alpha"
Str2 = 'Beta'
Str3 = """"GAMA String"""
Str4 = '''Alpha String'''
Int_num = 10
Float_num = 11.5

# List[] / Collection of DATA - Mutable

my_list = [Str1, Str2, Int_num, Float_num, "Devops", 201, 63.25]

# print list
print(my_list)

# Tuples() / Collection of DATA - E-mutable
my_tuple=(Str1, Str2, Int_num, Float_num, "Devops", 201, 63.25)

#print Tuples
print(my_tuple)

# Dictionary {Key:Value} / Collection of key-value pairs
my_dictionary = {"Name":"Saurabh", "Age":27, "Weight":59,"Skill":["Linux","Windows","AWS","DevOps"]}

# Print Dictionary
print(my_dictionary)

# print Variables Type
print("Variable my_list type is", type(my_list))
print("Variable my_tuples type is", type(my_tuple))
print("Variable my_dictionary type is", type(my_dictionary))

# Boolean
x = True
y = False

# Printing Boolean
print(x)
print(y)

print("x is a", type(x))
print("y is a ", type(y))


