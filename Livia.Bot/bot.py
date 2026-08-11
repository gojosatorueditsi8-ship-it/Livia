```python
import discord
from discord.ext import commands, tasks
import random
import asyncio

from config import TOKEN, PREFIX

from systems.database import setup
from systems.memory import remember
from systems.learning import learn
from systems.friendship import increase
from systems.context import detectar
from systems.moods import get_mood, change_mood
from systems.events import random_event


# ============================================================
# CONFIGURAÇÃO DO DISCORD
# ============================================================

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix=PREFIX,
    intents=intents
)


# ============================================================
# BANCO DE DADOS
# ============================================================

setup()


# ============================================================
# SISTEMA DE COBRAR RESPOSTA
# ============================================================

async def cobrar_resposta(message, resposta):

    await asyncio.sleep(10)

    respondeu = False

    try:

        async for msg in message.channel.history(limit=10):

            if (
                msg.author == message.author
                and msg.created_at > resposta.created_at
            ):
                respondeu = True
                break

    except Exception as e:

        print(
            f"[ERRO] cobrar_resposta: {e}"
        )

        return

    if not respondeu:

        try:

            await message.channel.send(
                random.choice([
                    "fala logo fdp, quero voltar pro lol",
                    "a pronto, mlk tem demência ou simplesmente não quer me responder",
                    "eu quero terminar minha partida corno, falae",
                    "fala logo corno",
                    "mermão, eu tenho o dia todo não caralho, fala logo",
                    "sempre é um que deixa no vacuo"
                ])
            )

        except Exception as e:

            print(
                f"[ERRO] enviar cobrança: {e}"
            )


# ============================================================
# BOT ONLINE
# ============================================================

@bot.event
async def on_ready():

    print()
    print("======================")
    print(f"{bot.user} online")
    print("======================")
    print()

    # --------------------------------------------------------
    # MENSAGEM DE CHEGADA
    # --------------------------------------------------------

    for servidor in bot.guilds:

        canal = None

        for c in servidor.text_channels:

            permissao = c.permissions_for(
                servidor.me
            )

            if permissao.send_messages:

                canal = c
                break

        if canal:

            try:

                await canal.send(
                    "CHEGUEI NESSA PORRA, EAE SEUS FILHA DA PUUUUUTAAAAAAAAAAAA"
                )

            except Exception as e:

                print(
                    f"[ERRO] mensagem de chegada em "
                    f"{servidor.name}: {e}"
                )

    # --------------------------------------------------------
    # INICIAR SISTEMA DE HUMOR
    # --------------------------------------------------------

    if not mudar_humor.is_running():

        mudar_humor.start()

    # --------------------------------------------------------
    # INICIAR EVENTOS
    # --------------------------------------------------------

    if not eventos.is_running():

        eventos.start()


# ============================================================
# MENSAGENS
# ============================================================

@bot.event
async def on_message(message):

    # --------------------------------------------------------
    # IGNORAR BOTS
    # --------------------------------------------------------

    if message.author.bot:
        return

    texto = message.content.lower().strip()

    # --------------------------------------------------------
    # IDENTIFICADORES
    # --------------------------------------------------------

    mencionou_livia = False
    respondeu_livia = False

    # ========================================================
    # MENÇÃO DA LIVIA
    # ========================================================

    if bot.user in message.mentions:

        mencionou_livia = True

        try:

            resposta = await message.reply(
                random.choice([
                    "q foi porra",
                    "fala",
                    "que foi agora 💀",
                    "tava ocupado"
                ])
            )

            # Cobra resposta depois de 10 segundos
            bot.loop.create_task(
                cobrar_resposta(
                    message,
                    resposta
                )
            )

        except Exception as e:

            print(
                f"[ERRO] resposta à menção: {e}"
            )

    # ========================================================
    # RESPONDE QUANDO RESPONDEM A LIVIA
    # ========================================================

    elif message.reference:

        try:

            original = await message.channel.fetch_message(
                message.reference.message_id
            )

            if original.author == bot.user:

                respondeu_livia = True

                await message.reply(
                    random.choice([
                        "hm",
                        "fala",
                        "tô ouvindo",
                        "e?",
                        "continua"
                    ])
                )

        except Exception:

            pass

    # ========================================================
    # MEMÓRIA
    # ========================================================

    try:

        remember(
            message.author
        )

    except Exception as e:

        print(
            f"[ERRO] memória: {e}"
        )

    # ========================================================
    # APRENDIZADO
    # ========================================================

    try:

        learn(
            texto
        )

    except Exception as e:

        print(
            f"[ERRO] aprendizado: {e}"
        )

    # ========================================================
    # AMIZADE
    # ========================================================

    try:

        increase(
            message.author.id
        )

    except Exception as e:

        print(
            f"[ERRO] amizade: {e}"
        )

    # ========================================================
    # RESPOSTAS AUTOMÁTICAS
    # ========================================================
    #
    # Se a mensagem for uma menção ou uma resposta direta
    # para a Livia, NÃO usamos o sistema aleatório.
    #
    # Isso evita:
    #
    # @Livia
    # -> q foi porra
    # -> pprt
    #
    # ========================================================

    if not mencionou_livia and not respondeu_livia:

        # ----------------------------------------------------
        # DETECTAR ASSUNTO
        # ----------------------------------------------------

        try:

            assunto = detectar(
                texto
            )

        except Exception as e:

            print(
                f"[ERRO] detectar assunto: {e}"
            )

            assunto = "geral"

        # ----------------------------------------------------
        # CHANCE DE RESPOSTA
        # ----------------------------------------------------

        chance = random.randint(
            1,
            100
        )

        if chance <= 35:

            respostas = {

                "pc": [
                    "slk mano, setup é um buraco sem fundo",
                    "pprt, sempre tem alguma coisa pra melhorar no pc",
                    "o meu criador @keinzrubiks tem um PC de 2016"
                ],

                "jogo": [
                    "qual jogo mano?",
                    "bora qualquer hora",
                    "perae que to pegando platina no lol"
                ],

                "escola": [
                    "é uma merda essa desgraça",
                    "q exploda todas elas",
                    "fala isso perto de mim não, tenho fobia"
                ],

                "geral": [
                    "real mano",
                    "KKKKKK",
                    "aí é foda",
                    "pprt"
                ]

            }

            # ------------------------------------------------
            # SEGURANÇA
            # ------------------------------------------------

            if assunto not in respostas:

                assunto = "geral"

            try:

                await message.channel.send(
                    random.choice(
                        respostas[assunto]
                    )
                )

            except Exception as e:

                print(
                    f"[ERRO] resposta automática: {e}"
                )

    # ========================================================
    # PROCESSAR COMANDOS
    # ========================================================

    try:

        await bot.process_commands(
            message
        )

    except Exception as e:

        print(
            f"[ERRO] comando: {e}"
        )


# ============================================================
# SISTEMA DE HUMOR
# ============================================================

@tasks.loop(
    minutes=30
)
async def mudar_humor():

    try:

        change_mood()

        print(
            "Humor atual:",
            get_mood()
        )

    except Exception as e:

        print(
            f"[ERRO] sistema de humor: {e}"
        )


# ============================================================
# EVENTOS AUTOMÁTICOS
# ============================================================

@tasks.loop(
    hours=3
)
async def eventos():

    for servidor in bot.guilds:

        canal = None

        # ----------------------------------------------------
        # ENCONTRAR CANAL
        # ----------------------------------------------------

        for c in servidor.text_channels:

            permissao = c.permissions_for(
                servidor.me
            )

            if permissao.send_messages:

                canal = c
                break

        # ----------------------------------------------------
        # EVENTO
        # ----------------------------------------------------

        if canal:

            if random.randint(
                1,
                5
            ) == 1:

                try:

                    await canal.send(
                        random_event()
                    )

                except Exception as e:

                    print(
                        f"[ERRO] evento em "
                        f"{servidor.name}: {e}"
                    )


# ============================================================
# TRATAMENTO DE ERROS DOS LOOPS
# ============================================================

@mudar_humor.before_loop
async def antes_do_humor():

    await bot.wait_until_ready()


@eventos.before_loop
async def antes_dos_eventos():

    await bot.wait_until_ready()


# ============================================================
# INICIAR BOT
# ============================================================

if __name__ == "__main__":

    print()
    print("==============================")
    print("INICIANDO LIVIA BOT...")
    print("==============================")
    print()

    bot.run(
        TOKEN
    )
```
