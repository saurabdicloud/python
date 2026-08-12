# Variable Length Arguments * kwargs(Keyword Arguments)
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

time_activity(10,20,10, hobby="Dance", sports="Cricket", fun="Driving", work="devops")