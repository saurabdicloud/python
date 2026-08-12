import time

# Nested for Loop
"""
Vaccines = ["Moderna", "Pfizer", "Sputnik v", "AstraZeneca"]

for vac in Vaccines:
    print("")
    print("I would like to take a shot of")
    for i in vac:
        print(i)
"""

# Time Function

x = 2
while True: # Condition
    print("The value of X is",x)
    print("Looping")
    x*=2
    time.sleep(1) # timestamp

print("Rest of the code...")