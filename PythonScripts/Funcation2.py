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
vac_feedback("Pfizer", 95)
# Order is very Important
#vac_feedback(45,"unknown")

# By using Keyword-Arguments
vac_feedback(efficacy=90,vac="Co-vaccine")
