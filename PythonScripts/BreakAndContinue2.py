# Use-case of Break and Continue statement

import random # Generate Random Result

Vaccines = ["Moderna", "Pfizer", "Sputnik v", "AstraZeneca", "CoronaVac"]
random.shuffle(Vaccines)
print(Vaccines)
LUCKY = random.choice(Vaccines)
print(LUCKY)

for vac in Vaccines:
    print(f"*************** Testing Vaccine {vac} ******************")
    if vac  == LUCKY:
        print("###################################")
        print(f"{LUCKY} Vaccine, Test Successfully")
        print("###################################")
        print()
        break
    print("###################################")
    print("Test Failed")
    print("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX")
    print()