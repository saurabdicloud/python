# Slicing Assignment

planet1="Closet of sun"
print(planet1)

# Indexing
print(planet1[0])
print(planet1[1])
print(planet1[2])

print(planet1[-1])
print(planet1[-2])
print(planet1[-3])

# Slicing a string, get a substring from string
print(planet1[1:4])
print(planet1[:])
print(planet1[:7])
print(planet1[11:])

# Slicing of tuples

"""
devops=("Linux", "Vagrant", "Bash Scripting", "AWS", "Python", "Ansible")

print(devops[0])
print(devops[4])
print(devops[-1])

print(devops[2:5])

print(devops[2:5][0])

print(devops[2:5][0][5:11])
print(devops[2:5][0][5:11][-1])
"""

# Slicing on List
"""
devops=["Linux", "Vagrant", "Bash Scripting", "AWS", "Python", "Ansible"]

print(devops[0])
print(devops[4])
print(devops[-1])

print(devops[2:5])

print(devops[2:5][0])

print(devops[2:5][0][5:11])
print(devops[2:5][0][5:11][-1])
"""
# Dictionary Example

Skills = {"DevOps":("AWS", "Jenkins", "Python", "Ansible"),"Development":["Java", "NodeJS", ".net"]}
print(Skills)
print(Skills["DevOps"])
print(Skills["Development"])
print(Skills["DevOps"][-1])
print(Skills["DevOps"])
print(Skills["DevOps"][-1][:3])



