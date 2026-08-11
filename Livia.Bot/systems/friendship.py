amizade = {}



def increase(user):

    amizade[user] = amizade.get(
        user,
        0
    ) + 1



def level(user):

    pontos = amizade.get(
        user,
        0
    )


    if pontos < 10:
        return "desconhecido"

    elif pontos < 50:
        return "conhecido"

    elif pontos < 200:
        return "parceiro"

    else:
        return "lenda do servidor"