"""Plano do vídeo sobre o Bohemian Grove: a floresta, a coruja, quem frequenta e a teoria do sacrifício.

Documentos: Porter Garnett, "The Bohemian Jinks: A Treatise" (Bohemian Club, 1908), domínio público,
archive.org bohemianjinkstre00garn; páginas a 200 dpi em /home/user/mk/grove/livros/pg, fotos do livro em
/home/user/mk/grove/img (recortadas do jp2). Trechos marcados com acha.py (caixas.json).
Filmes: Prelinger / Internet Archive (Redwood Saga 1940, Birds of Prey 1938, A Trip Down Market Street 1906).
Fotos de pessoas: retratos oficiais e acervos com licença conferida em docs/LISTA.md. Nenhuma imagem gerada por IA.
A filmagem de Alex Jones (2000) tem dono e NÃO entra.
"""
import json, pathlib

G = pathlib.Path("/home/user/mk/grove"); I = G / "img"; FT = G / "fotos"; PG = G / "livros/pg"
CENAS = {k: v for k, v in json.load(open(G / "cenas.json")).items() if k in ("RedwoodS1940", "BirdsofP1938", "TripDown1905")}
RAW = {k: G / "raw" / f"{k}.mp4" for k in CENAS}
AR = {k: 4 / 3 for k in CENAS}; PRE = {}
def C(k, *ts): return [("clip", k, t) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]

# ---------- filmes ----------
MATA = C("RedwoodS1940", 159, 207, 231, 244, 327)      # sequoias (Redwood Saga, 1940)
ARV = C("RedwoodS1940", 28, 165, 220, 236)               # homem ao pé de sequoia gigante
CORUJA = C("BirdsofP1938", 120, 193, 253, 282, 171)      # corujas (Birds of Prey, 1938)
SF = C("TripDown1905", 60, 200, 380, 560, 700)           # São Francisco, 1906

# ---------- documentos: Garnett, The Bohemian Jinks (1908) ----------
LV = "Porter Garnett, \"The Bohemian Jinks\", Bohemian Club, 1908"
CX = json.load(open(G / "caixas.json"))
IMPRESSA = {45: 17, 47: 19, 52: 22, 59: 27, 61: 29, 129: 75}
def g(b):   # caixas do pdftotext a 200 dpi; a página foi trocada pelo jp2 do arquivo, com o dobro do tamanho
    b = [2 * x for x in b]; h = b[3] - b[1]; return [b[0] - 8, round(b[1] + 0.05 * h), b[2] + 8, round(b[3] + 0.6 * h)]
def pg(pdf): return str(PG / f"p-{pdf:03d}.jpg")
def lv(k): pdf, cx = CX[k]; return (pg(pdf), [g(b) for b in cx], None, f"{LV}, p. {IMPRESSA.get(pdf, pdf)}")
def lvp(pdf, fy=0.4): return (pg(pdf), None, (0.5, fy, 0.95), f"{LV}, p. {IMPRESSA.get(pdf, pdf)}")
D = {k: lv(k) for k in ("1881", "corpse", "begins", "hoods", "owl", "disease", "1878")}
D.update({"p59": lvp(59), "p129": lvp(129, 0.5), "p47": lvp(47, 0.6)})

# fotos do livro de 1908 (o próprio clube, domínio público)
def lf(p, fy=0.45, larg=0.95, leg=""): return (str(I / f"garn{p}.jpg"), None, (0.5, fy, larg), f"{leg} · {LV}" if leg else LV)
D.update({
    "palco": lf("010", 0.5, 0.95, "O palco do Grove, de dia"), "peca": lf("027", 0.6, 0.95, "\"The Hamadryads\", 1904"),
    "trilha": lf("033", 0.6, 0.95, "No Grove"), "bar": lf("041", 0.6, 0.95, "O bar, a barbearia e a tenda de escrever"),
    "rio": lf("055", 0.5, 0.95, "O rio"), "clubhouse": lf("063", 0.5, 0.95, "A casa do clube"),
    "artistas": lf("071", 0.5, 0.95), "templebar": lf("077", 0.6, 0.95, "Temple Bar"),
    "grupo": lf("083", 0.5, 0.95), "circulo": lf("089", 0.5, 0.95), "jantar": lf("097", 0.5, 0.95),
    "varanda": lf("103", 0.5, 0.95), "camp": lf("109", 0.5, 0.95), "camp2": lf("115", 0.5, 0.95),
    "london": lf("121", 0.5, 0.95, "George Sterling e Jack London"), "buda": lf("127", 0.45, 0.95, "\"Buddha Jinks\", 1892"),
    "fogo": lf("135", 0.5, 0.95, "A iluminação, \"Faust Jinks\", 1897"), "lenhadores": lf("141", 0.45, 0.95, "\"The Triumph of Bohemia\", 1907"),
    "voo": lf("147", 0.5, 0.95, "Bastidores: o mecanismo do voo da coruja, 1907"), "noite": lf("155", 0.5, 0.95),
    "concerto": lf("161", 0.6, 0.95, "O concerto de domingo, 1907"), "socios": lf("167", 0.5, 0.95), "socios2": lf("173", 0.5, 0.95),
})

# ---------- fotos de pessoas e do Grove (licença em docs/LISTA.md) ----------
def foto(arq, fy=0.4, larg=0.95, fonte=""): return (str(FT / arq), None, (0.5, fy, larg), fonte)
FOTOS_D = {
    "hoover": foto("hoover.jpg", 0.3, 0.9, "Herbert Hoover, retrato oficial"),
    "eisenhower": foto("eisenhower.jpg", 0.3, 0.9, "Dwight Eisenhower, retrato oficial, 1959"),
    "nixon": foto("nixon.jpg", 0.3, 0.9, "Richard Nixon, retrato oficial"),
    "reagan": foto("reagan.jpg", 0.3, 0.9, "Ronald Reagan, retrato oficial, 1981"),
    "seaborg": foto("seaborg.jpg", 0.3, 0.9, "Glenn Seaborg, 1964"),
    "lawrence": foto("lawrence.jpg", 0.3, 0.9, "Ernest Lawrence"),
    "oppenheimer": foto("oppenheimer.jpg", 0.3, 0.9, "J. Robert Oppenheimer"),
    "groves": foto("groves.jpg", 0.3, 0.9, "General Leslie Groves"),
    "cronkite": foto("cronkite.jpg", 0.3, 0.9, "Walter Cronkite"),
    "shakespeare": foto("shakespeare.jpg", 0.35, 0.9, "William Shakespeare, retrato Chandos"),
    "nepomuceno": foto("nepomuceno.jpg", 0.35, 0.9, "São João Nepomuceno"),
    "moloch": foto("moloch.jpg", 0.45, 0.95, "\"Oferenda a Moloch\", Charles Foster, Bible Pictures (1897)"),
    "jones": foto("jones.jpg", 0.3, 0.9, "Alex Jones, 2024 · Gage Skidmore · CC BY-SA 2.0"),
    "ronson": foto("ronson.jpg", 0.3, 0.9, "Jon Ronson · Gage Skidmore · CC BY-SA 2.0"),
    "domhoff": foto("domhoff.jpg", 0.3, 0.9, "G. William Domhoff · CC BY-SA 4.0"),
    "losalamos": foto("losalamos.jpg", 0.5, 0.95, "Los Alamos · Los Alamos National Laboratory"),
    "fitas": foto("fitas.jpg", 0.5, 0.95, "O gravador do Salão Oval · Biblioteca Nixon"),
    "watergate": foto("watergate.jpg", 0.5, 0.95, "O complexo Watergate"),
    "montrio": foto("montrio.jpg", 0.5, 0.95, "Monte Rio, Califórnia"),
    "sequoias": foto("sequoias.jpg", 0.5, 0.95, "Sequoias da Califórnia"),
    "omaha": foto("omaha.jpg", 0.5, 0.95, "Omaha, Nebraska · Quintin Soloviev · CC BY 4.0"),
    "suprema": foto("suprema.jpg", 0.5, 0.95, "Suprema Corte da Califórnia"),
    "sonoma": foto("sonoma.jpg", 0.5, 0.95, "Condado de Sonoma · Anlace · CC BY-SA 3.0"),
    "f1967": foto("grove1967.jpg", 0.45, 0.95, "Owls Nest Camp, verão de 1967"),
    "coruja_f": (str(FT / "coruja.jpg"), None, (0.27, 0.5, 0.5), "A coruja do lago · Aarkwilde · CC BY-SA 3.0"),
    "lago_f": (str(FT / "coruja.jpg"), None, (0.5, 0.55, 0.95), "O lago e a coruja · Aarkwilde · CC BY-SA 3.0"),
    "cremacao_f": foto("cremacao.jpg", 0.5, 0.95, "Cremation of Care, 1907 · Gabriel Moulin"),
    "grove_f": foto("grove.jpg", 0.5, 0.95, "Bohemian Grove, vista aérea · Brianhama · CC BY-SA 4.0"),
    "entrada": foto("entrada.jpg", 0.5, 0.95, "Entrada lateral do Grove · Brianhama · CC BY-SA 4.0"),
    "corujaclube": foto("corujaclube.jpg", 0.4, 0.95, "A coruja na fachada do clube, São Francisco"),
    "ensaio1909": foto("ensaio1909.jpg", 0.5, 0.95, "Ensaio da peça do Grove, 1909"),
    "clube_f": foto("clube.jpg", 0.5, 0.95, "Bohemian Club, São Francisco · Wikophile1 · CC BY-SA 4.0"),
}
D.update({k: x for k, x in FOTOS_D.items() if pathlib.Path(x[0]).exists()})
FOTOS = {}
def F(k, reserva): return Dc(k) if k in D else reserva
def Fs(*ks): return [x for k in ks for x in F(k, [])]

TITULO = ("BOHEMIAN GROVE", "a floresta, a coruja e a teoria", ("doc", "fogo"))

T_ = {"ABERTURA": "vermelho", "UM CLUBE DE JORNALISTAS": "ambar", "A FLORESTA": "verde", "A CORUJA E O FOGO": "vermelho",
      "OS PRESIDENTES": "azul", "O QUE NIXON DISSE NA FITA": "petroleo", "A BOMBA": "ambar", "OS INFILTRADOS": "azul",
      "A CÂMERA ESCONDIDA": "vermelho", "DE ONDE VEM MOLOCH": "ambar", "O HOMEM QUE ACREDITOU": "vermelho",
      "AS MULHERES DE FORA": "petroleo", "O QUE DÁ PARA AFIRMAR": "verde"}
NOMES_CAP = {k: k for k in T_}

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
ESTILO = dict(cinema=True, tint=T_, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.05,
              cama=-24, golpe=-3, lufs=-16.0,
              trilha=[(_M / "piano-horror-francisco-alvear.mp3", "ABERTURA", -16),
                      (_M / "tapis-eugenio-mininni.mp3", "UM CLUBE DE JORNALISTAS", -19),
                      (_M / "echoes-andrew-ev.mp3", "A CORUJA E O FOGO", -16),
                      (_M / "tapis-eugenio-mininni.mp3", "OS PRESIDENTES", -19),
                      (_M / "echoes-andrew-ev.mp3", "A CÂMERA ESCONDIDA", -16),
                      (_M / "piano-horror-francisco-alvear.mp3", "O HOMEM QUE ACREDITOU", -17),
                      (_M / "echoes-andrew-ev.mp3", "O QUE DÁ PARA AFIRMAR", -16)])
AVISO = "FOTOS E LIVRO DO PRÓPRIO CLUBE (1908) · FILMES DE ARQUIVO PÚBLICO"

KEY = [("abril de mil oitocentos e setenta e dois", "1872"), ("dez por cento dos sócios", "10% ARTISTAS"),
       ("primeiro acampamento de verão", "1878"), ("mais de mil hectares", "+1.000 HECTARES"),
       ("duas mil e quinhentas pessoas", "~2.500"), ("São mais de cem", "+100 CAMPS"),
       ("pela primeira vez em mil oitocentos e oitenta e um", "1881"), ("o roteiro foi fixado", "1923"),
       ("Em julho de mil novecentos e cinquenta", "JULHO/1950"), ("Em julho de mil novecentos e sessenta e sete", "JULHO/1967"),
       ("Em setembro de mil novecentos e quarenta e dois", "SET/1942"), ("Em junho de mil novecentos e oitenta", "1980"),
       ("Em julho de mil novecentos e oitenta e nove", "1989"), ("setenta e cinco mil dólares", "US$ 75.000"),
       ("Em quinze de julho do ano dois mil", "15/07/2000"), ("dezenove de janeiro de dois mil e dois", "19/01/2002"),
       ("Em mil novecentos e setenta e oito, o governo", "1978"), ("Em mil novecentos e oitenta e sete", "1987"),
       ("Em dois mil e dezenove", "2019"), ("quarenta das cinquenta maiores", "40 DAS 50")]
LISTA = [("Herbert Hoover, presidente", "HOOVER"), ("Um era o general Dwight Eisenhower", "EISENHOWER"),
         ("chamado Richard Nixon", "NIXON"), ("Nela aparecem Nixon, Ronald Reagan", "REAGAN")]
CARDS = [("aranhas que tecem não vêm aqui.", "\"WEAVING SPIDERS COME NOT HERE\"", "amarelo"),
         ("A cremação da preocupação.", "CREMATION OF CARE", "vermelho"),
         ("Sacrifício ritual.", "\"RITUAL SACRIFICE\"", "vermelho"),
         ("uma festa de fraternidade que cresceu demais.", "\"AN OVERGROWN FRAT PARTY\"", "amarelo"),
         ("Moloch.", "MOLOCH", "vermelho"),
         ("Estava armado.", "ARMADO", "vermelho"),
         ("Sem imprensa, sem mulheres, sem registro.", "SEM IMPRENSA · SEM MULHERES · SEM REGISTRO", "branco")]

POOL = {   # rostos de pessoas só entram por regra; aqui só livro, fotos sem rosto conhecido e filmes
    "ABERTURA": Dc("fogo", "noite", "rio") + MATA + CORUJA,
    "UM CLUBE DE JORNALISTAS": Dc("socios", "socios2", "artistas", "clubhouse") + SF,
    "A FLORESTA": Dc("trilha", "bar", "templebar", "camp", "camp2", "varanda", "circulo", "jantar", "palco") + MATA,
    "A CORUJA E O FOGO": Dc("fogo", "noite", "voo", "p59", "begins", "hoods") + CORUJA + Fs("coruja_f", "cremacao_f"),
    "OS PRESIDENTES": Dc("palco", "concerto", "circulo", "grupo") + MATA,
    "O QUE NIXON DISSE NA FITA": Dc("jantar", "grupo", "socios") + Fs("fitas", "watergate") + MATA,
    "A BOMBA": Dc("trilha", "clubhouse") + Fs("losalamos") + MATA,
    "OS INFILTRADOS": Dc("bar", "jantar", "lenhadores", "peca", "camp") + Fs("entrada", "ensaio1909") + MATA,
    "A CÂMERA ESCONDIDA": Dc("noite", "fogo", "hoods", "p129") + CORUJA + Fs("cremacao_f", "coruja_f"),
    "DE ONDE VEM MOLOCH": Dc("owl", "disease", "p129") + CORUJA + MATA[:2],
    "O HOMEM QUE ACREDITOU": Dc("noite", "fogo", "trilha") + MATA + Fs("coruja_f"),
    "AS MULHERES DE FORA": Dc("socios", "socios2", "bar", "grupo") + Fs("suprema", "sonoma") + MATA,
    "O QUE DÁ PARA AFIRMAR": Dc("circulo", "concerto", "rio", "palco") + MATA + Fs("grove_f"),
}

FOGO = Dc("fogo"); NOITE = Dc("noite"); LAGO = Dc("rio"); CAPUZ = Dc("hoods")
R = [
# ABERTURA
("Uma floresta de sequoias", MATA[:1]), ("Já é noite.", NOITE), ("À beira de um lago", F("lago_f", LAGO)),
("Um barco atravessa a água devagar", LAGO), ("Dentro dele vai um corpo", Dc("corpse")),
("Figuras de capuz recebem", CAPUZ), ("Atrás do altar existe uma coruja", F("coruja_f", CORUJA[:1])),
("Uma voz grave ecoa", CORUJA[1:2]), ("E o corpo é queimado.", FOGO), ("Essa cena é real.", F("cremacao_f", Dc("begins"))),
("Ela foi filmada com uma câmera escondida", NOITE),
("Entre os homens que já passaram", Fs("hoover", "eisenhower", "nixon", "reagan") or Dc("socios")),
("O lugar se chama Bohemian Grove", F("grove_f", MATA[1:2])), ("que ali a elite do mundo", FOGO + CORUJA[2:3]),
("Porque essa lenda já colocou um homem armado", NOITE),
# UM CLUBE DE JORNALISTAS
("A história começa em São Francisco", SF[:1]), ("Um grupo de jornalistas resolveu", SF[1:2]),
("O nome escolhido foi Bohemian Club", F("clube_f", Dc("clubhouse"))), ("Nos primeiros anos, os sócios eram escritores", Dc("london")),
("Banqueiros.", SF[2:3]), ("Donos de ferrovia.", SF[3:4]), ("Empresários.", Dc("socios2")),
("Em mil oitocentos e setenta e oito, o clube fez", Dc("1878")), ("No fim do século, o clube comprou", F("montrio", LAGO)),
("Hoje são mais de mil hectares", F("sequoias", MATA[2:3])),
# A FLORESTA
("Na entrada, o clube deixou o lema escrito", F("corujaclube", Dc("palco"))), ("A ideia é que ninguém vem ali", F("corujaclube", Dc("palco"))),
("Ninguém dorme numa barraca comum", Dc("camp")), ("Alguns têm casas de madeira", Dc("varanda")),
("Durante o dia tem peças de teatro", Dc("palco", "concerto")), ("É uma frase de Shakespeare", F("shakespeare", Dc("peca"))),
("O padroeiro do clube é um santo", F("nepomuceno", MATA[3:4])), ("Segundo a tradição, ele morreu", F("nepomuceno", MATA[3:4])),
("E o símbolo do clube, desde o começo", CORUJA[:1]),
# A CORUJA E O FOGO
("A coruja do lago foi construída", F("coruja_f", CORUJA[1:2])), ("É oca, feita de concreto", F("coruja_f", Dc("voo"))),
("Ela foi feita pela primeira vez", Dc("1881")), ("Um barco atravessa o lago levando", Dc("corpse")),
("Homens de capuz levam a figura", CAPUZ), ("Segundo um jornalista que esteve lá", F("cronkite", CORUJA[2:3])),
("A figura é queimada.", FOGO), ("Um teatro feito por um clube", Dc("buda", "lenhadores")),
("Homens poderosos, de capuz", Dc("p129") + FOGO),
# OS PRESIDENTES
("Herbert Hoover, presidente", F("hoover", Dc("socios"))), ("Um era o general Dwight Eisenhower", F("eisenhower", Dc("grupo"))),
("chamado Richard Nixon", F("nixon", Dc("grupo"))), ("Dois anos depois, os dois seriam eleitos", Fs("eisenhower", "nixon") or Dc("grupo")),
("Nixon voltou ao Grove para dar", F("nixon", Dc("palco"))), ("Existe uma foto daquele verão", F("f1967", Dc("templebar"))),
("Nela aparecem Nixon, Ronald Reagan", F("f1967", []) + Fs("reagan", "seaborg")), ("Nixon e Reagan seriam presidentes", Fs("nixon", "reagan")),
("No livro de memórias", F("nixon", Dc("palco"))), ("Um ano e meio depois, Nixon tomou posse", F("nixon", [])),
# O QUE NIXON DISSE NA FITA
("Nixon gravava as conversas", F("fitas", F("nixon", []))), ("Essas gravações vieram a público", F("watergate", F("fitas", []))),
("Numa fita de mil novecentos e setenta e um", F("fitas", F("nixon", []))), ("Ele descreve o lugar com um insulto", F("nixon", [])),
("Um presidente que frequentava", F("nixon", [])),
# A BOMBA
("Em setembro de mil novecentos e quarenta e dois", F("losalamos", MATA[:1])),
("Os anfitriões eram Ernest Lawrence", Fs("lawrence", "oppenheimer") or MATA[:1]),
("E o general que comandaria o projeto", F("groves", [])),
# OS INFILTRADOS
("E algumas pessoas foram até lá descobrir", F("entrada", MATA[:1])), ("Ele se passou por convidado", F("entrada", Dc("bar"))),
("Weiss descreveu a cerimônia da coruja", Dc("voo", "peca")), ("E descreveu os homens mais poderosos", Dc("jantar", "bar")),
# A CÂMERA ESCONDIDA
("Um era Alex Jones", F("jones", NOITE)), ("O outro era o cameraman", NOITE),
("Os dois se misturaram aos convidados", Dc("circulo") + NOITE), ("Segundo ele, uma cerimônia da antiga religião", FOGO),
("Junto com ele estava o jornalista britânico", F("ronson", MATA[:1])), ("Ronson viu a mesma cerimônia", F("ronson", [])),
("Mais tarde Ronson disse", F("ronson", [])), ("Que o que queimava era uma efígie", Dc("hoods")),
("Uma viu um ritual satânico", FOGO), ("A outra viu velhos ricos", Dc("lenhadores")),
# DE ONDE VEM MOLOCH
("Moloch é um deus antigo", F("moloch", FOGO)), ("A teoria diz que a coruja do Grove é Moloch", F("coruja_f", CORUJA[:1])),
("O problema é que Moloch", F("moloch", FOGO)), ("A coruja é o símbolo do clube desde", CORUJA[1:2]),
("O sociólogo que mais estudou", F("domhoff", CORUJA[2:3])), ("a coruja foi escolhida por ser sábia", CORUJA[3:4]),
("No começo dos anos noventa", F("omaha", MATA[:1])), ("Isso fazia parte de um escândalo maior", F("omaha", [])),
# O HOMEM QUE ACREDITOU
("O plano dele era queimar a coruja", F("coruja_f", CORUJA[:1])), ("do filme de Alex Jones", F("jones", NOITE)),
# AS MULHERES DE FORA
("No fim, a Justiça da Califórnia", F("suprema", Dc("socios"))), ("Em mil novecentos e oitenta e sete, a Suprema Corte", F("suprema", [])),
("Em dois mil e dezenove, uma autoridade do condado", F("sonoma", MATA[:1])), ("No mesmo ano, o condado anunciou", F("sonoma", [])),
# O QUE DÁ PARA AFIRMAR
("O sociólogo William Domhoff", F("domhoff", Dc("socios"))), ("A conclusão dele não é a da teoria", F("domhoff", [])),
("Lembra do Nixon?", F("nixon", [])), ("Disse que fez um discurso fora dos registros", F("nixon", Dc("palco"))),
("A cerimônia da coruja é teatro", Dc("lenhadores")), ("A ligação com Moloch", F("moloch", CORUJA[:1])),
("É a conversa que acontece de dia", LAGO),
]
R = [(s, p) for s, p in R if p]
