import random


eventos = [

    "mano, alguém ainda tá acordado?",
    "esse servidor tá muito quieto 💀",
    "do nada lembrei que esse chat existe",
    "alguém jogando alguma coisa?"

]


def random_event():

    return random.choice(
        eventos
    )