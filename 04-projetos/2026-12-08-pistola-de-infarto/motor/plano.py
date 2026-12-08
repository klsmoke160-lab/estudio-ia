"""Plano do vídeo sobre a pistola de dardos da CIA ("pistola de infarto") e as mortes atribuídas a ela.

Documentos: Senado dos EUA, Comitê Church, "Hearings, Volume 1: Unauthorized Storage of Toxic Agents" (16-18/09/1975),
archive.org Church-Committee-Hearings-Volume1-Toxic-Agents, páginas a 200 dpi em /home/user/mk/pist/pdf/pg (número do
PDF; página impressa = PDF - 4 até a p. 91, - 3 até a p. 187, - 2 depois), trechos achados com motor/acha.py.
Filmes: arquivo público dos EUA (Prelinger / Internet Archive), os mesmos do vídeo dos testes biológicos.
Fotos: acervos com licença conferida em docs/LISTA.md. Nenhuma imagem gerada por IA. A foto da AP de Church com a
pistola tem copyright e NÃO entra.
"""
import json, pathlib

B = pathlib.Path("/home/user/mk/pist"); PG = B / "pdf/pg"; I = B / "img"
BIO = pathlib.Path("/home/user/mk/bio")
CENAS = {k: v for k, v in json.load(open(BIO / "cenas.json")).items() if k in ("BW51", "ATB", "BAC")}
RAW = {k: BIO / "raw" / f"{k}.mp4" for k in CENAS}
AR = {k: 4 / 3 for k in CENAS}; PRE = {}
def C(k, *ts): return [("clip", k, t) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]

# ---------- filmes de arquivo ----------
# BW51 "What You Should Know About Biological Warfare" (Defesa Civil Federal, 1951)
# ATB  "The Atom and Biological Science" (laboratórios, anos 1950) · BAC "Bacteria: Friend and Foe" (1953)
BW = lambda *t: C("BW51", *t); ATB = lambda *t: C("ATB", *t); BAC = lambda *t: C("BAC", *t)
LAB = ATB(404, 420); MICRO = BAC(588, 376); PERIGO = ATB(632, 491); INST = ATB(647, 664)
HOSP = BW(340, 229); GENTE = BW(88, 391); PAPEL = BW(283); CIDADE = BW(34, 342); PLACA = BAC(574, 578)

# ---------- documentos: Vol. 1 das audiências ----------
V1 = "Senado dos EUA, Comitê Church, audiências sobre toxinas, set. 1975, vol. 1"
def impressa(pdf): return pdf - 4 if pdf <= 95 else (pdf - 3 if pdf <= 190 else pdf - 2)
def g(b):   # as caixas do pdftotext ficam meia linha acima do texto impresso: desce e alarga
    h = b[3] - b[1]; return [b[0] - 4, round(b[1] - 0.1 * h), b[2] + 4, round(b[3] + 0.55 * h)]
def v(pdf, caixas=None, foco=None): return (str(PG / f"p{pdf}.jpg"), [g(b) for b in caixas] if caixas else None, foco, f"{V1}, p. {impressa(pdf)}")
CX = json.load(open(pathlib.Path(__file__).with_name("caixas.json")))
def c(k): return CX[k][1]
SIL = [[128, 592, 510, 617]]
OPN = [[267, 140, 483, 162]]

D = {
    "evid": v(5, c("evid")), "ilegal": v(6, c("ilegal")), "abertura": v(5, None, (0.5, 0.35, 0.95)),
    "cofre": v(10, c("cofre")), "cobra": v(10, c("cobra")), "11g": v(11, c("11g")), "powers": v(11, c("powers")),
    "micro": v(15, c("micro")), "14k": v(20, c("14k")),
    "mira": v(21, c("mira")), "bateria": v(21, c("bateria")), "eletric": v(21, c("eletric")), "silencio": v(21, SIL),
    "cem": v(21, c("cem")), "percep": v(21, c("percep")), "autopsia": v(21, c("autopsia")), "percebe": v(21, c("percebe")),
    "assass": v(21, c("assass")), "seria": v(21, c("seria")), "coracao": v(21, c("coracao")), "p17": v(21, None, (0.5, 0.45, 0.95)),
    "experim": v(23, c("experim")), "nouse": v(23, c("nouse")),
    "quimico": v(62, c("quimico")), "destroy": v(78, c("destroy")), "op": v(95, OPN),
    "helms": v(104, c("helms")), "terco": v(143, c("terco")), "55k": v(144, c("55k")),
    "army": v(164, c("army")), "bengala": v(171, c("bengala")), "guarda": v(171, c("guarda")),
    "matar": v(178, c("matar")), "vietna": v(178, c("vietna")), "caes": v(180, c("caes")),
    "platina": v(165, [[586, 181, 980, 206], [103, 210, 384, 235]]), "colou": v(164, [[517, 1573, 979, 1598]]),
    "humano": v(173, [[333, 1249, 900, 1274]]), "semanas": v(173, [[322, 1360, 577, 1388]]),
    "saxi": v(194, c("saxi")), "morte": v(194, c("morte")), "inventario": v(194, None, (0.5, 0.3, 0.95)),
}

# ---------- fotos (arquivos renomeados em /home/user/mk/pist/img; licença em docs/LISTA.md) ----------
def foto(arq, fy=0.4, larg=0.95, fonte=""): return (str(I / arq), None, (0.5, fy, larg), fonte)
FOTOS_D = {
    "colby": foto("colby.jpg", 0.35, 0.9, "William Colby, diretor da CIA (1973-1976)"),
    "helms_f": foto("helms.jpg", 0.35, 0.9, "Richard Helms, diretor da CIA (1966-1973)"),
    "gottlieb": foto("gottlieb.jpg", 0.35, 0.9, "Sidney Gottlieb, químico da CIA"),
    "church": foto("church.jpg", 0.35, 0.9, "Senador Frank Church · Senado dos EUA"),
    "tower": foto("tower.jpg", 0.35, 0.9, "Senador John Tower · Senado dos EUA"),
    "goldwater": foto("goldwater.jpg", 0.35, 0.9, "Senador Barry Goldwater · Senado dos EUA"),
    "mondale": foto("mondale.jpg", 0.35, 0.9, "Senador Walter Mondale · Senado dos EUA"),
    "hart": foto("hart.jpg", 0.35, 0.9, "Senador Gary Hart · Senado dos EUA"),
    "audiencia": foto("senado-1975-baker-goldwater.jpg", 0.5, 0.95, "Audiência do Comitê Church, 16/09/1975 · Senate Historical Office"),
    "nixon": foto("nixon.jpg", 0.35, 0.9, "Richard Nixon"),
    "detrick": foto("detrick.jpg", 0.5, 0.95, "Fort Detrick, Maryland · Exército dos EUA"),
    "powers_f": foto("powers.jpg", 0.35, 0.9, "Francis Gary Powers"),
    "lumumba": foto("lumumba.jpg", 0.35, 0.9, "Patrice Lumumba, 1960 · Harry Pot / Anefo, Nationaal Archief · CC BY 4.0"),
    "castro": foto("castro.jpg", 0.35, 0.9, "Fidel Castro"),
    "molecula": foto("saxitoxina.png", 0.5, 0.8, "Saxitoxina, fórmula estrutural"),
    "marley": foto("marley.jpg", 0.35, 0.9, "Bob Marley"),
    "breitbart": foto("breitbart.jpg", 0.35, 0.9, "Andrew Breitbart, 2012 · Mark Taylor · CC BY 2.0"),
    "kilgallen": foto("kilgallen.jpg", 0.35, 0.9, "Dorothy Kilgallen"),
    "chavez": foto("chavez.jpg", 0.35, 0.9, "Hugo Chávez, 2011 · Roberto Stuckert Filho / PR · CC BY-SA 2.0"),
    "jk": foto("jk.jpg", 0.35, 0.9, "Juscelino Kubitschek"),
    "jango": foto("jango.jpg", 0.3, 0.9, "João Goulart, foto oficial, 1961"),
    "lacerda": foto("lacerda.jpg", 0.35, 0.9, "Carlos Lacerda"),
    "neruda": foto("neruda.jpg", 0.35, 0.9, "Pablo Neruda"),
    "frei": foto("frei.jpg", 0.35, 0.9, "Eduardo Frei Montalva · Gobierno de Chile · CC BY 3.0 CL"),
    "markov": foto("markov.jpg", 0.35, 0.9, "Georgi Markov"),
    "litvinenko": foto("litvinenko.jpg", 0.35, 0.9, "Alexander Litvinenko"),
}
# só entram as fotos que já foram baixadas e conferidas; as outras caem para documento ou filme
D.update({k: x for k, x in FOTOS_D.items() if pathlib.Path(x[0]).exists()})
FOTOS = {}
def F(k, reserva):  # foto se existir, senão a reserva
    return Dc(k) if k in D else reserva

TITULO = ("UMA ARMA MUITO SÉRIA", "a pistola que a CIA mostrou ao Senado", ("doc", "seria"))

T_ = {"ABERTURA": "vermelho", "A SALA DO SENADO": "azul", "O COFRE": "ambar", "A ORDEM DE NIXON": "petroleo",
      "A PISTOLA": "vermelho", "FORT DETRICK": "verde", "FOI USADA?": "azul", "POR QUE INFARTO": "ambar",
      "AS MORTES DA INTERNET": "petroleo", "O BRASIL DE 1976": "vermelho", "VENENOS NA AMÉRICA DO SUL": "verde",
      "VENENOS QUE DEIXARAM PROVA": "azul", "O QUE DÁ PARA AFIRMAR": "vermelho"}
NOMES_CAP = {k: k for k in T_}

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
ESTILO = dict(cinema=True, tint=T_, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.05,
              cama=-24, golpe=-3, lufs=-16.0,
              trilha=[(_M / "echoes-andrew-ev.mp3", "ABERTURA", -15),
                      (_M / "piano-horror-francisco-alvear.mp3", "O COFRE", -17),
                      (_M / "tapis-eugenio-mininni.mp3", "FORT DETRICK", -18),
                      (_M / "echoes-andrew-ev.mp3", "O BRASIL DE 1976", -16),
                      (_M / "piano-horror-francisco-alvear.mp3", "VENENOS QUE DEIXARAM PROVA", -17),
                      (_M / "echoes-andrew-ev.mp3", "O QUE DÁ PARA AFIRMAR", -15)])
AVISO = "DOCUMENTOS ORIGINAIS DO SENADO DOS EUA · FILMES DE ARQUIVO PÚBLICO"

KEY = [("onze vírgula quatro gramas", "11,4 g"), ("cinquenta e cinco mil pessoas", "55.000"), ("pelo menos catorze mil", "14.000"),
       ("cem metros, eu acredito", "100 M"), ("necessidade operacional", "\"OPERATIONAL NEED\""),
       ("vinte e cinco de novembro de mil novecentos e sessenta e nove", "25/11/1969"),
       ("catorze de fevereiro de mil novecentos e setenta", "14/02/1970"), ("pelo menos oito planos", "8 PLANOS"),
       ("num intervalo de nove meses", "9 MESES")]
LISTA = [("Juscelino Kubitschek foi o primeiro", "JK · 22/08/1976"), ("João Goulart foi o segundo", "JANGO · 06/12/1976"),
         ("Carlos Lacerda foi o terceiro", "LACERDA · 21/05/1977")]
CARDS = [("Morte em segundos.", "\"DEATH IN SECONDS\"", "amarelo"),
         ("Uma arma muito séria.", "\"A VERY SERIOUS WEAPON\"", "amarelo"),
         ("Não há registro de nenhum uso real.", "\"NO RECORD OF ANY ACTUAL USE\"", "amarelo")]

def Fs(*ks): return [x for k in ks for x in F(k, [])]
POOL = {   # rostos de pessoas só entram por regra (frase que fala da pessoa); aqui só documentos, filmes e fotos sem rosto
    "ABERTURA": Dc("p17", "seria", "eletric") + Fs("audiencia") + LAB,
    "A SALA DO SENADO": Fs("audiencia") + Dc("abertura", "evid", "ilegal") + PAPEL,
    "O COFRE": Dc("inventario", "saxi", "cofre", "11g") + LAB + PLACA,
    "A ORDEM DE NIXON": Dc("destroy", "quimico", "op", "helms") + PAPEL + INST,
    "A PISTOLA": Dc("p17", "mira", "bateria", "cem", "percep", "silencio") + PERIGO,
    "FORT DETRICK": Dc("army", "bengala", "platina", "semanas") + LAB + MICRO,
    "FOI USADA?": Dc("nouse", "experim", "powers") + PAPEL + LAB,
    "POR QUE INFARTO": Dc("morte", "coracao", "saxi") + MICRO + HOSP,
    "AS MORTES DA INTERNET": PAPEL + GENTE + HOSP,
    "O BRASIL DE 1976": CIDADE + GENTE + PAPEL,
    "VENENOS NA AMÉRICA DO SUL": LAB + MICRO + PAPEL,
    "VENENOS QUE DEIXARAM PROVA": Dc("guarda", "bengala") + CIDADE + LAB + PERIGO,
    "O QUE DÁ PARA AFIRMAR": Dc("p17", "nouse", "inventario", "seria") + PAPEL,
}

R = [
# ABERTURA
("Dezesseis de setembro de mil novecentos", F("audiencia", Dc("abertura"))),
("Numa sala do Senado americano", F("colby", Dc("p17")) + Dc("p17")),
("Parecia uma quarenta e cinco comum", Dc("mira")), ("Mas funcionava com uma bateria", Dc("bateria")),
("O senador que presidia a audiência perguntou se o alvo", F("church", Dc("percep")) + Dc("percep")),
("O senador perguntou se aquilo apareceria", Dc("autopsia")), ("A resposta ficou registrada no papel", Dc("percebe")),
("Então o senador disse que", Dc("assass")), ("E o diretor da CIA corrigiu", Dc("seria")),
("Quase cinquenta anos depois", HOSP), ("Nesse vídeo eu vou mostrar", Dc("inventario") + F("jango", Dc("evid"))),
("E vou mostrar também onde a prova acaba", Dc("nouse")),
# A SALA DO SENADO
("Em mil novecentos e setenta e cinco, os Estados Unidos", F("nixon", PAPEL)),
("Naquele clima, o Senado criou", F("audiencia", Dc("abertura"))), ("Quem presidia era o senador Frank Church", F("church", Dc("abertura"))),
("A primeira audiência pública", Dc("abertura")), ("Na abertura, Frank Church anunciou", Dc("evid")),
("E resumiu o problema numa frase", Dc("ilegal")),
("Durante três dias", F("colby", PAPEL) + F("helms_f", PAPEL)),
("Tudo o que eles disseram foi impresso", Dc("abertura")),
# O COFRE
("A história começa num depósito", Dc("cofre")), ("No dia vinte de maio", LAB), ("Segundo o depoimento de William Colby", Dc("cobra")),
("Toxina de marisco é o nome popular", F("molecula", LAB)), ("O inventário anexado", Dc("saxi")),
("ataca os sistemas cardiovascular", Dc("morte")), ("Onze gramas parece pouco.", PLACA), ("Mas o cientista do Exército", Dc("terco")),
("E fez a conta", Dc("55k")), ("Frank Church citou outra estimativa", Dc("14k")), ("São estimativas feitas", LAB),
# A ORDEM DE NIXON
("Para entender por que aquele veneno", F("nixon", PAPEL)), ("Em vinte e cinco de novembro", F("nixon", PAPEL)),
("Em catorze de fevereiro", Dc("destroy")), ("Os documentos mostram o que aconteceu", INST),
("O homem que guardou esse material", LAB), ("No Senado, Gordon disse", Dc("quimico")),
("Um senador perguntou se ele tinha guardado", Dc("op")), ("E o chefe dele?", F("helms_f", Dc("helms"))),
("No segundo dia de audiência, Helms disse", Dc("helms")), ("O relatório final do comitê, publicado", PAPEL),
# A PISTOLA
("Agora, a arma.", Dc("p17")), ("No primeiro dia, dezesseis de setembro", F("colby", Dc("p17"))),
("A transcrição guarda o diálogo", Dc("mira")), ("Funciona por eletricidade.", Dc("eletric")),
("Church perguntou se ela disparava", Dc("silencio")), ("Church perguntou o alcance", Dc("cem")),
("O nome técnico que aparece", Dc("micro")), ("Em outras palavras, um aparelho", Dc("micro")),
("Foi aí que veio a pergunta", Dc("percep")), ("Church perguntou se a ideia", Dc("autopsia")),
("E então Church disse a frase", Dc("assass", "seria")), ("Repare numa coisa.", Dc("p17")), ("A única vez que a palavra coração", Dc("coracao")),
# FORT DETRICK
("A pistola não foi inventada", F("detrick", LAB)), ("Dentro de Fort Detrick existia", INST), ("MKNAOMI era o irmão", F("gottlieb", MICRO)),
("No terceiro dia de audiência, depôs", PAPEL), ("Ele contou que a CIA aparecia", Dc("army")),
("Senseney confirmou que o dardo", Dc("bengala", "guarda")), ("Ele também explicou como o dardo", Dc("colou")), ("A solução, segundo Senseney", Dc("platina")),
("E tem um detalhe que ficou registrado", Dc("semanas")), ("Um senador quis saber se aquilo", Dc("humano")),
("Sobre a versão do Exército", Dc("matar", "vietna")),
("Senseney disse que a CIA tinha encomendado", Dc("caes")), ("E Frank Church completou", Dc("caes")),
# FOI USADA?
("Essa é a pergunta que todo mundo faz", PAPEL), ("O senador John Tower", F("tower", Dc("experim"))),
("acho que apenas em experimentos", Dc("experim", "nouse")), ("O relatório final do comitê foi na mesma", PAPEL),
("O único uso documentado", Dc("powers")), ("Em maio de mil novecentos e sessenta, o piloto", F("powers_f", Dc("powers"))),
("Em mil novecentos e sessenta, Sidney Gottlieb", F("gottlieb", LAB) + F("lumumba", PAPEL)),
("Contra Fidel Castro", F("castro", PAPEL)), ("Então o quadro que os documentos mostram", Dc("nouse")),
# POR QUE INFARTO
("A saxitoxina bloqueia os canais", F("molecula", MICRO)), ("O veneno de cobra guardado", Dc("cobra")),
("Mas isso não vale para hoje", LAB), ("E o famoso dardo de gelo", Dc("p17")),
# AS MORTES DA INTERNET
("O caso mais famoso é o de Bob Marley", F("marley", PAPEL)), ("O blogueiro americano Andrew Breitbart", F("breitbart", HOSP)),
("A jornalista Dorothy Kilgallen", F("kilgallen", PAPEL)), ("Em dezembro de dois mil e onze", F("chavez", PAPEL)),
# O BRASIL DE 1976
("Em mil novecentos e sessenta e seis, três", F("jk", CIDADE) + F("jango", GENTE) + F("lacerda", PAPEL)),
("Juscelino Kubitschek foi o primeiro", F("jk", CIDADE)), ("Em dois mil e catorze, a Comissão Nacional", PAPEL),
("João Goulart foi o segundo", F("jango", GENTE)), ("Em dois mil e treze, o corpo de Jango", LAB),
("Carlos Lacerda foi o terceiro", F("lacerda", PAPEL)),
# VENENOS NA AMÉRICA DO SUL
("O poeta Pablo Neruda", F("neruda", PAPEL)), ("O ex-presidente chileno Eduardo Frei", F("frei", PAPEL)),
# VENENOS QUE DEIXARAM PROVA
("Em sete de setembro de mil novecentos e setenta e oito", F("markov", CIDADE)), ("É quase exatamente a arma", Dc("guarda")),
("Em dois mil e seis, o ex-agente russo", F("litvinenko", LAB)),
# O QUE DÁ PARA AFIRMAR
("A pistola existiu.", Dc("p17")), ("O veneno existiu.", Dc("inventario")), ("Mas o diretor da CIA disse ao Senado", Dc("nouse")),
("O que torna essa história assustadora", Dc("seria")),
# rostos colados na frase que fala da pessoa
("A imprensa passou a chamar o grupo", F("church", PAPEL)),
("Gordon respondeu com duas palavras", Dc("op")),
("O alvo era o primeiro-ministro Patrice Lumumba", F("lumumba", PAPEL)), ("Lumumba foi preso e fuzilado", F("lumumba", PAPEL)),
("Castro morreu de velhice", F("castro", PAPEL)),
("Marley morreu em mil novecentos e oitenta", F("marley", PAPEL)), ("O legista de Los Angeles", F("breitbart", HOSP)),
("Chávez morreu em dois mil e treze", F("chavez", PAPEL)),
("Em vinte e dois de agosto de", F("jk", CIDADE)), ("A causa oficial foi um ataque cardíaco", F("jango", GENTE)),
("suspeita sobre Jango", F("jango", GENTE)), ("Até hoje não há sentença", F("neruda", PAPEL)),
("Ela foi derrubada", F("frei", PAPEL)), ("Mas o suspeito que os documentos apontam", F("jango", PAPEL)),

]
