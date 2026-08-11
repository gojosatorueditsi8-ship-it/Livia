assuntos = {

    "pc":[
        "gpu",
        "ram",
        "processador",
        "setup"
    ],

    "jogo":[
        "jogar",
        "minecraft",
        "roblox",
        "fps"
    ],

    "escola":[
        "prova",
        "nota",
        "professor"
    ]

}



def detectar(texto):

    for assunto, palavras in assuntos.items():

        for palavra in palavras:

            if palavra in texto.lower():

                return assunto


    return "geral"