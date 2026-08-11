python
# ============================================================
# RAGEBAIT SYSTEM - LIVIA BOT
# ============================================================

import re
import time
import random
from collections import defaultdict, deque


# ============================================================
# CONFIGURAÇÃO
# ============================================================

MAX_RAGE = 100

HISTORY_SIZE = 15

RAGE_DECAY_SECONDS = 30

RAGE_DECAY_AMOUNT = 3


# ============================================================
# ESTADO DAS SESSÕES
# ============================================================

# user_id -> estado
sessions = {}

# user_id -> últimas mensagens
history = defaultdict(
    lambda: deque(
        maxlen=HISTORY_SIZE
    )
)

# user_id -> último momento em que provocou
last_rage_time = {}


# ============================================================
# PALAVRAS / PADRÕES
# ============================================================

# Palavras ofensivas usadas diretamente contra a Livia.
# O contexto ainda é analisado antes de contar como ragebait.

INSULTS = {
    "burra",
    "burro",
    "idiota",
    "inútil",
    "inutil",
    "lerda",
    "lerdo",
    "patética",
    "patetica",
    "patético",
    "patetico",
    "ruim",
    "lixo",
    "fraca",
    "fraco",
    "horrível",
    "horrivel",
}


# Provocações mais claras.

PROVOCATIONS = [

    r"\bvc\s+é\s+ruim\b",
    r"\bvocê\s+é\s+ruim\b",

    r"\bvc\s+joga\s+mal\b",
    r"\bvocê\s+joga\s+mal\b",

    r"\bnao\s+sabe\s+jogar\b",
    r"\bnão\s+sabe\s+jogar\b",

    r"\bskill\s+issue\b",

    r"\bget\s+good\b",

    r"\bez\b",

    r"\beasy\b",

    r"\bperdeu\b",

    r"\btu\s+é\s+ruim\b",
    r"\btu\s+joga\s+mal\b",
]


# Deboche / provocação indireta.

MOCKING = [

    r"\bkkkk+\b",
    r"\bkkk+\b",

    r"\bhaha+\b",
    r"\bhehe+\b",

    r"\blmao\b",
    r"\brofl\b",

    r"\bskill issue\b",

    r"\bez\b",
    r"\beasy\b",

]


# Abreviações / erros comuns.
#
# IMPORTANTE:
# ERRO SOZINHO NÃO É RAGEBAIT.
#
# Eles só recebem pontuação quando a mensagem já
# contém algum outro sinal de provocação.

WRITING_ERRORS = [

    r"\bvc\b",
    r"\bq\b",
    r"\bqm\b",
    r"\bnao\b",
    r"\bconcerteza\b",
    r"\bagente\b",
]


# ============================================================
# NORMALIZAÇÃO
# ============================================================

def normalize(text):

    text = text.lower().strip()

    # Remove excesso de espaços
    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text


# ============================================================
# DETECTAR INSULTO
# ============================================================

def detect_insult(text):

    words = set(
        re.findall(
            r"\b[\wÀ-ÿ]+\b",
            text
        )
    )

    encontrados = words.intersection(
        INSULTS
    )

    if not encontrados:
        return 0

    # Limita a pontuação
    return min(
        25,
        12 + (len(encontrados) * 3)
    )


# ============================================================
# DETECTAR PROVOCAÇÃO
# ============================================================

def detect_provocation(text):

    score = 0

    for pattern in PROVOCATIONS:

        if re.search(
            pattern,
            text
        ):
            score += 10

    return min(
        score,
        35
    )


# ============================================================
# DETECTAR DEBOCHE
# ============================================================

def detect_mocking(text):

    score = 0

    for pattern in MOCKING:

        if re.search(
            pattern,
            text
        ):
            score += 4

    return min(
        score,
        15
    )


# ============================================================
# DETECTAR ERROS
# ============================================================

def detect_writing_errors(text):

    encontrados = 0

    for pattern in WRITING_ERRORS:

        if re.search(
            pattern,
            text
        ):
            encontrados += 1

    return min(
        encontrados * 2,
        8
    )


# ============================================================
# DETECTAR REPETIÇÃO
# ============================================================

def detect_repetition(
    user_id,
    text
):

    user_history = history[
        user_id
    ]

    if not user_history:
        return 0

    repeticoes = 0

    for old_message in user_history:

        if old_message == text:

            repeticoes += 1

    return min(
        repeticoes * 5,
        15
    )


# ============================================================
# ANALISAR MENSAGEM
# ============================================================

def analyze_message(
    user_id,
    message
):

    text = normalize(
        message
    )

    insult = detect_insult(
        text
    )

    provocation = detect_provocation(
        text
    )

    mocking = detect_mocking(
        text
    )

    writing_error = detect_writing_errors(
        text
    )

    repetition = detect_repetition(
        user_id,
        text
    )

    # --------------------------------------------------------
    # ERROS DE ESCRITA NÃO SÃO PROVOCAÇÃO SOZINHOS
    # --------------------------------------------------------

    if (
        insult > 0
        or provocation > 0
        or mocking > 0
    ):

        error_score = writing_error

    else:

        error_score = 0

    # --------------------------------------------------------
    # SCORE FINAL
    # --------------------------------------------------------

    score = (
        insult
        + provocation
        + mocking
        + error_score
        + repetition
    )

    score = min(
        score,
        50
    )

    # --------------------------------------------------------
    # CLASSIFICAÇÃO
    # --------------------------------------------------------

    is_ragebait = (
        score >= 8
    )

    if score >= 30:

        intensity = "alta"

    elif score >= 18:

        intensity = "media"

    elif score >= 8:

        intensity = "baixa"

    else:

        intensity = "nenhuma"

    # --------------------------------------------------------
    # SALVAR HISTÓRICO
    # --------------------------------------------------------

    history[
        user_id
    ].append(
        text
    )

    return {

        "ragebait": is_ragebait,

        "score": score,

        "intensity": intensity,

        "insult": insult,

        "provocation": provocation,

        "mocking": mocking,

        "writing_error": error_score,

        "repetition": repetition,

        "message": text
    }


# ============================================================
# INICIAR RAGEBAIT
# ============================================================

def start_session(
    user_id
):

    sessions[
        user_id
    ] = {

        "rage": 0,

        "started": time.time(),

        "messages": 0
    }

    history[
        user_id
    ].clear()

    last_rage_time.pop(
        user_id,
        None
    )


# ============================================================
# ENCERRAR RAGEBAIT
# ============================================================

def stop_session(
    user_id
):

    sessions.pop(
        user_id,
        None
    )

    history.pop(
        user_id,
        None
    )

    last_rage_time.pop(
        user_id,
        None
    )


# ============================================================
# VERIFICAR SE ESTÁ ATIVO
# ============================================================

def is_active(
    user_id
):

    return (
        user_id in sessions
    )


# ============================================================
# ATUALIZAR IRRITAÇÃO
# ============================================================

def update_rage(
    user_id,
    analysis
):

    if not is_active(
        user_id
    ):

        return 0

    state = sessions[
        user_id
    ]

    now = time.time()

    # --------------------------------------------------------
    # DIMINUIR IRRITAÇÃO COM O TEMPO
    # --------------------------------------------------------

    if user_id in last_rage_time:

        elapsed = (
            now
            - last_rage_time[user_id]
        )

        if elapsed >= RAGE_DECAY_SECONDS:

            intervals = int(
                elapsed
                // RAGE_DECAY_SECONDS
            )

            decrease = (
                intervals
                * RAGE_DECAY_AMOUNT
            )

            state["rage"] = max(
                0,
                state["rage"]
                - decrease
            )

    # --------------------------------------------------------
    # AUMENTAR IRRITAÇÃO
    # --------------------------------------------------------

    if analysis["ragebait"]:

        state["rage"] += (
            analysis["score"]
        )

        state["rage"] = min(
            state["rage"],
            MAX_RAGE
        )

        last_rage_time[
            user_id
        ] = now

    # --------------------------------------------------------
    # MENSAGEM NORMAL
    # --------------------------------------------------------

    else:

        state["rage"] = max(
            0,
            state["rage"] - 2
        )

    state[
        "messages"
    ] += 1

    return state[
        "rage"
    ]


# ============================================================
# PEGAR IRRITAÇÃO
# ============================================================

def get_rage(
    user_id
):

    if not is_active(
        user_id
    ):

        return 0

    return sessions[
        user_id
    ]["rage"]


# ============================================================
# NÍVEL DE IRRITAÇÃO
# ============================================================

def get_rage_level(
    rage
):

    if rage >= 85:

        return "explodindo"

    if rage >= 65:

        return "muito_irritada"

    if rage >= 40:

        return "irritada"

    if rage >= 20:

        return "impaciente"

    if rage > 0:

        return "incomodada"

    return "normal"


# ============================================================
# CONTEXTO PARA A PERSONALIDADE DA LIVIA
# ============================================================

def get_response_context(
    user_id,
    analysis
):

    rage = get_rage(
        user_id
    )

    return {

        "rage": rage,

        "level": get_rage_level(
            rage
        ),

        "analysis": analysis,

        "history": list(
            history[user_id]
        )
    }


# ============================================================
# RESPOSTAS DE FALLBACK
# ============================================================

RESPONSES = {

    "incomodada": [

        "começou...",

        "lá vem. porque me programaram pra isso?",

        "vai começar mesmo? @keinzrubiks deleta a programação",

        "aham. continua. sem pai do carai"
    ],


    "impaciente": [

        "tu tá fazendo força pra me irritar, né? xifrudo",

        "cara, você realmente não desiste. corno do carai",

        "já entendi que você quer me provocar. agora para, corno do carai, tenho q terminar de amassar o cara no roblox",

        "isso foi uma tentativa bem fraca de me irritar. Sinceramente KKKKKKKKKKKKKK"
    ],


    "irritada": [

        "você tá insistindo nisso por quê? corno do carai",

        "mano, você não cansa? Parece o @keinzrubiks desesperado pelo pagamento em robux do @SollanumWilliam",

        "eu tô começando a perder a paciência contigo. Serião mermo, já basta esse sistema merda de ragebait",

        "continua. vamos ver até onde vai essa palhaçada. E depois eu toro o @keinzrubiks no cacete"
    ],


    "muito_irritada": [

        "NÃO, SÉRIO. VOCÊ NÃO VAI PARAR?",

        "você tá testando minha paciência de propósito, tenho ctz nessa desgraça.",

        "já passou da hora de você parar de provocar. to puta já com o @keinzrubiks que programou esse sistema lixo",

        "eu literalmente tô perdendo a paciência aqui. jaja eu me suicido desse jeito"
    ],


    "explodindo": [

        "O SEU FILHA DA PUTA MERMÃO, QUIETO, O @keinzrubiks JA ME IRRITOU DEMAIS PROGRAMANDO ESSE SISTEMA DE RAGEBAIT DE FILHA DA PUTA",

        "PARABÉNS. @keinzrubiks SUA PUTA, DELETA ESSA PROGRAMAÇÃO DE RAGEBAIT, CORNO",

        "ERA ISSO QUE VOCÊ QUERIA @keinzrubiks? CONSEGUIU.",

        "EU NÃO AGUENTO MAIS ESSA PALHAÇADA @keinzrubiks."
    ],


    "normal": [

        "hm",

        "fala",

        "e aí?",

        "continua"
    ]
}


# ============================================================
# RESPOSTA DE EMERGÊNCIA
# ============================================================

def fallback_response(
    user_id
):

    rage = get_rage(
        user_id
    )

    level = get_rage_level(
        rage
    )

    respostas = RESPONSES.get(
        level,
        RESPONSES["normal"]
    )

    return random.choice(
        respostas
    )


# ============================================================
# LIMPEZA DE SESSÕES ANTIGAS
# ============================================================

def cleanup_sessions():

    now = time.time()

    expired = []

    for user_id, state in sessions.items():

        elapsed = (
            now
            - state["started"]
        )

        # Sessões com mais de 1 hora
        if elapsed > 3600:

            expired.append(
                user_id
            )

    for user_id in expired:

        stop_session(
            user_id
        )


# ============================================================
# FIM DO SISTEMA
# ============================================================
