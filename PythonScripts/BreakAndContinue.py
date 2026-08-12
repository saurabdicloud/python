# Break Statement
"""
for i in "DevOps":
    print(i)
    if i == "O":
        print("Found my data.")
        break
print("Rest of code..")
"""
# Continue/Skip Statement

for i in "DevOps":
    if i == "O":
        print("Found my data.")
        continue
    print(f"Value of i is {i}")
print("Rest of code..")
