import random


moods = [

    "normal",
    "animado",
    "cansado",
    "caótico"

]


current = "normal"



def change_mood():

    global current

    current = random.choice(
        moods
    )



def get_mood():

    return current