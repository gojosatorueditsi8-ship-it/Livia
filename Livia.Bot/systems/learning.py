import random


palavras = {}


def learn(texto):

    palavras_texto = texto.lower().split()

    for palavra in palavras_texto:

        if len(palavra) > 3:

            palavras[palavra] = palavras.get(
                palavra,
                0
            ) + 1



def get_word():

    if not palavras:
        return None


    favoritas = sorted(
        palavras,
        key=palavras.get,
        reverse=True
    )


    return random.choice(
        favoritas[:10]
    )