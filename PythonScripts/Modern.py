import random
def time_activity(*args,**kwargs):
    """
    Input : Multiple values for minutes, key=value pair activity
    Output : Returns sum of minutes * random minute spect on a random activity
    :param args:
    :param kwargs:
    :return:
    """
    #print(args)
    #print(kwargs)
    min = sum(args) + random.randint(0,60)
    #print(min)
    choice = random.choice(list(kwargs.keys()))
    #print(choice)
    print(f"Your have to spend {min} for {kwargs[choice]}")

def vac_feedback(vac,efficacy):
    print(f"{vac} Vaccine is having {efficacy} % efficacy.")
    if (efficacy > 75) and (efficacy <= 75):
        print("Seems not effective, Needs more trails")
    elif (efficacy > 75) and (efficacy < 90):
        print("Can consider this vaccine.")
    elif efficacy >= 90:
        print("Sure, will take the shot.")
    else:
        print("Needs many more trails.")

def order_food(min_order, *args):
    print(f"You have ordered: {min_order}")
    #print(args)
    for item in args:
        print(f"You have ordered: {item}")
    print("Your food will be delivered in 30mins.")
    print("Enjoy the party...")

def greetings(msg="Morning"):
    print(f"Good {msg}!")
    print("Welcome to the function.")