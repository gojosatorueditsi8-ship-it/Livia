import random

from responses.normal import NORMAL
from responses.games import GAMES
from responses.reactions import REACTIONS


BANCO = {}

BANCO.update(NORMAL)
BANCO.update(GAMES)
BANCO.update(REACTIONS)



def responder(texto):

    # chance de responder
    if random.randint(1,100) > 35:
        return None


    for palavra in BANCO:

        if palavra in texto:

            return random.choice(
                BANCO[palavra]
            )


    respostas = [

        "pprt",
        "KKKKKK",
        "real mano",
        "aí complica",
        "não tanko 💀"

    ]


    return random.choice(respostas)