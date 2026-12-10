"""Plano do vídeo sobre Karl Koch: o hacker de Hannover, o KGB, os 75 centavos de Clifford Stoll e a morte na floresta.

Documento: Clifford Stoll, "Stalking the Wily Hacker", Communications of the ACM, maio de 1988 (pdf do National
Security Archive), páginas a 150 dpi em /home/user/mk/koch/livros/stoll; trechos marcados com acha.py (caixas.json).
Filmes: Prelinger / Internet Archive e National Archives, domínio público (The Wall 1962, Berlin 1961, Fairchild 1960,
Data Processing 1970, Vision in the Forest 1957, Redwood Saga 1940).
Fotos: Wikimedia Commons com licença conferida em docs/LISTA.md. Nenhuma imagem gerada por IA.
O filme "23" (1998), o documentário de Plasberg (2023) e a capa do livro de Stoll têm dono e NÃO entram.
"""
import json, pathlib

K = pathlib.Path("/home/user/mk/koch"); G = pathlib.Path("/home/user/mk/grove")
FT = K / "fotos"; ST = K / "livros/stoll"
_c = json.load(open(K / "cenas.json")); _g = json.load(open(G / "cenas.json"))
CENAS = {k: _c[k] for k in ("Wall1962", "Berlin1961", "Fairchild1960", "DataProc1970", "Forest1957")}
CENAS["RedwoodS1940"] = _g["RedwoodS1940"]
RAW = {k: K / "raw" / f"{k}.mp4" for k in CENAS}; RAW["RedwoodS1940"] = G / "raw/RedwoodS1940.mp4"
AR = {k: 4 / 3 for k in CENAS}; PRE = {}
def C(k, *ts): return [("clip", k, t) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]

# ---------- filmes ----------
MURO = C("Wall1962", 23, 46, 81, 349, 427, 337, 431, 535)       # o Muro (The Wall, USIA 1962)
NOITE = C("Wall1962", 338, 43, 407, 539)                         # arame, sombra, rua vazia (sem tela preta)
BERLIM = C("Berlin1961", 11, 16, 63, 58, 72, 77, 84, 2)           # Berlim 1961 (cinejornal Universal)
COMP = C("Fairchild1960", 232, 180, 206, 129, 801, 981, 1059, 1105)   # salas de computador
ESCURO = C("Fairchild1960", 559, 180)                            # painel no escuro
DADOS = C("DataProc1970", 95, 184, 204, 234, 318, 466, 480, 600, 610, 87)   # máquinas de dados, sem rostos
MATA = C("RedwoodS1940", 236, 207, 165, 112) + C("Forest1957", 136) + C("RedwoodS1940", 220, 159, 187)   # só árvores (conferido o brilho)

# ---------- documento: Stoll, CACM 1988 ----------
LV = "Clifford Stoll, \"Stalking the Wily Hacker\", Communications of the ACM, maio de 1988"
CX = json.load(open(K / "caixas.json"))
def pad(b): return [b[0] - 6, b[1] - 3, b[2] + 14, b[3] + 4]
def pg(n): return str(ST / f"p-{n:02d}.jpg")
def lv(k): n, cx = CX[k]; return (pg(n), [pad(b) for b in cx], None, f"{LV}, p. {483 + n}")
def lvp(n, fy=0.4, larg=0.95): return (pg(n), None, (0.5, fy, larg), f"{LV}, p. {483 + n}")
D = {k: lv(k) for k in CX}
D.update({"p1": lvp(1, 0.25), "fig1": lvp(4, 0.45), "fig2": lvp(8, 0.45), "p5": lvp(5, 0.3)})

# ---------- fotos (licença em docs/LISTA.md) ----------
def foto(arq, fy=0.4, larg=0.95, fonte=""): return (str(FT / arq), None, (0.5, fy, larg), fonte)
FOTOS_D = {
    "koch": (str(FT / "koch.jpg"), None, (0.55, 0.45, 0.95), "Karl Koch, Hildesheim, 1985 · Schnittwerk · CC BY-SA 4.0"),
    "koch_r": (str(FT / "koch.jpg"), None, (0.62, 0.45, 0.5), "Karl Koch, 1985 · Schnittwerk · CC BY-SA 4.0"),
    "stoll": foto("stoll.jpg", 0.35, 0.9, "Clifford Stoll, 2017 · heipei · CC BY-SA 2.0"),
    "muro86": foto("muro86.jpg", 0.5, 0.95, "O Muro de Berlim, 1986 · Noir · CC BY-SA 3.0"),
    "checkpoint": foto("checkpoint.jpg", 0.5, 0.95, "Checkpoint Charlie, 1963 · Roger Wollstadt · CC BY-SA 2.0"),
    "guillaume": foto("guillaume.jpg", 0.4, 0.95, "Willy Brandt e Günter Guillaume · Pelz · CC BY-SA 3.0"),
    "brandt": foto("brandt.jpg", 0.35, 0.9, "Willy Brandt, 1980 · Bundesarchiv / Engelbert Reineke · CC BY-SA 3.0 de"),
    "kh11": foto("kh11.jpg", 0.5, 0.95, "Modelo do satélite KH-11 · Giuseppe De Chiara · CC BY-SA 3.0"),
    "chernobyl": foto("chernobyl.jpg", 0.5, 0.95, "Chernobil, 1986 · IAEA Imagebank · CC BY-SA 2.0"),
    "julich": foto("julich.jpg", 0.5, 0.95, "Centro de pesquisa de Jülich · Bodoklecksel · CC BY-SA 3.0"),
    "celle": foto("celle.jpg", 0.5, 0.95, "Celle · CC BY-SA 3.0"),
    "hannover": foto("hannover.jpg", 0.5, 0.95, "Hannover · H. Helmlechner · CC BY-SA 4.0"),
    "weishaupt": foto("weishaupt.jpg", 0.35, 0.9, "Adam Weishaupt, fundador dos Illuminati da Baviera · domínio público"),
    "piramide": foto("piramide.jpg", 0.5, 0.8, "O olho na pirâmide, nota de um dólar · domínio público"),
    "atari": foto("atari.jpg", 0.5, 0.95, "Atari 1040ST · Bill Bertram · CC BY-SA 2.5"),
    "acoplador": foto("acoplador.jpg", 0.5, 0.95, "Acoplador acústico · G. Edward Johnson · domínio público"),
    "modem": foto("modem.jpg", 0.5, 0.95, "Modem acústico · secretlondon123 · CC BY-SA 2.0"),
    "losalamos": foto("losalamos.jpg", 0.5, 0.95, "Los Alamos · Los Alamos National Laboratory"),
    "gorbachev": foto("gorbachev.jpg", 0.3, 0.9, "Mikhail Gorbachev, 1985 · RIA Novosti · CC BY-SA 3.0"),
    "reagan": foto("reagan.jpg", 0.3, 0.9, "Ronald Reagan, retrato oficial, 1981"),
    "pentagono": foto("pentagono.jpg", 0.5, 0.95, "O Pentágono · Touch Of Light · CC BY-SA 4.0"),
    "vax": foto("vax.jpg", 0.5, 0.95, "Computador VAX-11/780 · Emiliano Russo · domínio público"),
    "vt100": foto("vt100.jpg", 0.5, 0.95, "Terminal DEC VT100 · Jason Scott · CC BY 2.0"),
    "wilson": foto("wilson.jpg", 0.35, 0.9, "Robert Anton Wilson · frankenstoen · CC BY 2.0"),
    "arpanet": foto("arpanet.jpg", 0.5, 0.95, "Mapa da ARPANET, março de 1977 · domínio público"),
    "teletype": foto("teletype.jpg", 0.5, 0.95, "Teletipo · Rama & Musée Bolo · CC BY-SA 2.0 fr"),
    "ccc": foto("ccc.jpg", 0.5, 0.95, "Chaos Computer Club, 2003 · Paul Vlaar · CC BY-SA 3.0"),
    "wau": foto("wau.jpg", 0.35, 0.9, "Wau Holland, fundador do Chaos Computer Club · Werner Pieper"),
    "lbl1938": foto("lbl1938.jpg", 0.5, 0.95, "Laboratório de Berkeley, 1938 · Lawrence Berkeley National Laboratory"),
    "lbl": foto("lbl.jpg", 0.5, 0.95, "Laboratório Lawrence Berkeley · Departamento de Energia dos EUA"),
    "gifhorn": foto("gifhorn.jpg", 0.5, 0.95, "Gifhorn · Stefan Flöper · CC BY-SA 4.0"),
    "kgb": foto("kgb.jpg", 0.5, 0.7, "Emblema do KGB"),
}
D.update({k: x for k, x in FOTOS_D.items() if pathlib.Path(x[0]).exists()})
FOTOS = {}
def F(k, reserva): return Dc(k) if k in D else reserva
def Fs(*ks): return [x for k in ks for x in F(k, [])]

TITULO = ("KARL KOCH", "o hacker que caçava os Illuminati", ("doc", "koch" if "koch" in D else "p1"))

T_ = {"ABERTURA": "vermelho", "O LIVRO DO PAI": "ambar", "HAGBARD": "verde", "BERLIM ORIENTAL": "azul",
      "SETENTA E CINCO CENTAVOS": "petroleo", "A ARMADILHA": "verde", "O GAROTO QUE QUERIA SAIR": "ambar",
      "A NOITE DE DOIS DE MARÇO": "azul", "O ÚLTIMO ALMOÇO": "vermelho", "O NÚMERO VINTE E TRÊS": "vermelho",
      "O QUE DÁ PARA AFIRMAR": "petroleo"}
NOMES_CAP = {k: k for k in T_}

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
ESTILO = dict(cinema=True, tint=T_, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.05,
              cama=-24, golpe=-3, lufs=-16.0, voz_original=True,
              trilha=[(_M / "piano-horror-francisco-alvear.mp3", "ABERTURA", -16),
                      (_M / "tapis-eugenio-mininni.mp3", "O LIVRO DO PAI", -19),
                      (_M / "echoes-andrew-ev.mp3", "BERLIM ORIENTAL", -16),
                      (_M / "tapis-eugenio-mininni.mp3", "SETENTA E CINCO CENTAVOS", -19),
                      (_M / "echoes-andrew-ev.mp3", "A NOITE DE DOIS DE MARÇO", -16),
                      (_M / "piano-horror-francisco-alvear.mp3", "O ÚLTIMO ALMOÇO", -17),
                      (_M / "echoes-andrew-ev.mp3", "O QUE DÁ PARA AFIRMAR", -16)])
AVISO = "DOCUMENTOS ORIGINAIS · FILMES DE ARQUIVO PÚBLICO ILUSTRATIVOS"

KEY = [("Junho de mil novecentos e oitenta e nove", "JUNHO/1989"), ("Ele tinha vinte e três anos", "23 ANOS"),
       ("Tinha sumido no dia vinte e três de maio", "23 DE MAIO"),
       ("vinte e dois de julho de mil novecentos e sessenta e cinco", "22/07/1965"),
       ("Em mil novecentos e setenta e nove, o pai", "1979"), ("Em mil novecentos e oitenta e dois, Karl", "1982"),
       ("Em agosto de mil novecentos e oitenta e quatro", "AGO/1984"), ("duzentos e quarenta mil marcos", "240.000 MARCOS"),
       ("Em mil novecentos e oitenta e cinco, ele", "1985"), ("Em uma de cada vinte máquinas", "1 EM 20"),
       ("Em mil novecentos e oitenta e seis, eles", "1986"), ("cerca de noventa mil", "~90.000 MARCOS"),
       ("Agosto de mil novecentos e oitenta e seis", "AGO/1986"), ("Faltavam setenta e cinco centavos", "US$ 0,75"),
       ("cerca de quatrocentos e cinquenta computadores", "~450 COMPUTADORES"), ("Conseguiu entrar em mais de trinta", "+30"),
       ("Em abril de mil novecentos e oitenta e seis", "ABR/1986"), ("Em fevereiro de mil novecentos e oitenta e sete", "FEV/1987"),
       ("Em junho daquele ano", "JUN/1987"), ("O preço era dez mil marcos", "10.000 MARCOS"),
       ("Em julho de mil novecentos e oitenta e oito", "JUL/1988"), ("Dois de março de mil novecentos e oitenta e nove", "02/03/1989"),
       ("No dia vinte e três de maio de mil novecentos e oitenta e nove", "23/05/1989"),
       ("Em fevereiro de mil novecentos e noventa", "FEV/1990"), ("de catorze meses a dois anos", "14 MESES A 2 ANOS"),
       ("Em mil novecentos e noventa e oito", "1998"), ("em dois mil e vinte e três, o jornalista", "2023")]
LISTA = [("chamado Markus Hess", "MARKUS HESS"), ("chamado Dirk Brezinski", "DIRK BREZINSKI"),
         ("chamado Peter Carl", "PETER CARL"), ("E do outro lado do Muro de Berlim estava o KGB", "KGB")]
CARDS = [("Mas Karl não leu como piada.", "ILLUMINATUS!", "amarelo"),
         ("Não voltou.", "23/05/1989", "vermelho"),
         ("É aqui que a história vira lenda.", "23", "vermelho"),
         ("Para Stoll, aquilo só tinha um nome: espionagem.", "ESPIONAGEM", "vermelho"),
         ("O que nunca foi provado é que outra pessoa esteve envolvida.", "NUNCA PROVADO", "branco")]

POOL = {   # rostos de pessoas só entram por regra
    "ABERTURA": MATA + MURO[:2] + COMP[:2],
    "O LIVRO DO PAI": Fs("hannover", "wilson") + DADOS + MATA[:2],
    "HAGBARD": Fs("atari", "acoplador", "ccc", "vt100") + COMP + DADOS,
    "BERLIM ORIENTAL": BERLIM + MURO + NOITE + Fs("muro86", "checkpoint"),
    "SETENTA E CINCO CENTAVOS": Dc("p1", "fig1") + Fs("lbl", "lbl1938", "vax", "teletype") + COMP,
    "A ARMADILHA": Dc("p5", "fig1", "fig2") + Fs("modem", "vt100") + COMP + DADOS,
    "O GAROTO QUE QUERIA SAIR": Fs("hannover", "julich") + NOITE + DADOS + MATA[:2],
    "A NOITE DE DOIS DE MARÇO": NOITE + BERLIM[:3] + Fs("hannover", "pentagono", "losalamos") + COMP[:3],
    "O ÚLTIMO ALMOÇO": MATA + Fs("hannover", "gifhorn"),
    "O NÚMERO VINTE E TRÊS": MATA + NOITE + Fs("piramide", "weishaupt"),
    "O QUE DÁ PARA AFIRMAR": Fs("celle") + MATA + COMP[:3] + MURO[:2],
}

KOCH = F("koch", MATA[:1]); STOLL = F("stoll", COMP[:1])
R = [
# ABERTURA
("Uma floresta no norte da Alemanha", MATA[:1]), ("A polícia encontra um carro abandonado", MATA[1:2]),
("Perto dele, no chão, está um corpo", MATA[2:3]), ("O corpo é de Karl Koch", F("koch_r", KOCH)),
("Ele tinha vinte e três anos", KOCH), ("Tinha sumido no dia vinte e três", MATA[3:4]),
("Três meses antes, a televisão alemã", NOITE[:1]), ("Karl era um dos hackers que venderam", F("kgb", MURO[:1]) + COMP[:1]),
("E ele era a testemunha", KOCH), ("A polícia disse que foi suicídio", MATA[4:5]),
("Nesse vídeo eu vou contar como um garoto", F("koch_r", KOCH) + F("piramide", [])),
("Como um astrônomo americano", STOLL + Dc("agosto")), ("E o que os documentos dizem", MATA[:1]),
# O LIVRO DO PAI
("Karl Werner Lothar Koch nasceu", F("hannover", KOCH)), ("A infância não foi fácil", DADOS[:1]),
("Karl gostava de astronomia", F("koch_r", KOCH)), ("Em mil novecentos e setenta e nove, o pai", F("wilson", DADOS[1:2])),
("O livro é uma sátira", F("weishaupt", []) + F("piramide", [])), ("No livro, existe um personagem", F("piramide", MATA[:1])),
("E existe um número que aparece", F("piramide", [])), ("Em mil novecentos e oitenta e dois, Karl comprou", F("atari", COMP[:1])),
("Em agosto de mil novecentos e oitenta e quatro", KOCH),
# HAGBARD
("Segundo a biografia escrita", F("hannover", DADOS[:1])), ("Foi nessa época que ele conheceu", NOITE[:1]),
("Era o nome que ele usava", F("acoplador", COMP[:1])), ("Karl estava convencido", F("piramide", [])),
("Em mil novecentos e oitenta e cinco, ele e outros", F("ccc", COMP[2:3])), ("O grupo depois virou a filial", F("wau", []) + F("ccc", [])),
("Naquele tempo, a internet ainda", F("arpanet", COMP[3:4])), ("Em uma de cada vinte máquinas", Dc("fabrica")),
# BERLIM ORIENTAL
("No grupo de Karl havia um programador", COMP[4:5] + DADOS[2:3]), ("Foi dele a ideia", DADOS[3:4]),
("E do outro lado do Muro de Berlim", F("muro86", MURO[:1]) + F("kgb", [])), ("Em mil novecentos e oitenta e seis, eles", F("checkpoint", BERLIM[:1]) + BERLIM[1:2]),
("Depois, um oficial soviético", NOITE[1:2]), ("Os hackers entregaram", COMP[5:6]),
("Peter Carl virou o mensageiro", MURO[4:5] + BERLIM[3:4]), ("O KGB queria programas", F("gorbachev", []) + DADOS[4:5]),
("Quanto eles ganharam", NOITE[2:3]), ("Enquanto isso, quem fazia o trabalho", COMP[6:7]),
# SETENTA E CINCO CENTAVOS
("Agosto de mil novecentos e oitenta e seis", F("lbl1938", COMP[:1])), ("Laboratório Lawrence Berkeley", F("lbl", COMP[:1])),
("Clifford Stoll era astrônomo", STOLL), ("Uma das primeiras tarefas", Dc("agosto")), ("Faltavam setenta e cinco", Dc("agosto")),
("Alguém tinha usado o computador", F("vax", COMP[1:2])), ("E descobriu que tinha um invasor", Dc("fig1")),
("Stoll tomou uma decisão estranha", STOLL), ("E passou a imprimir tudo", F("teletype", COMP[2:3])),
("No artigo que publicou em maio", Dc("titulo")), ("O invasor tentou entrar", Dc("450")),
("A maioria era de bases militares", Dc("militar") + F("pentagono", [])), ("E ele procurava sempre", Dc("palavras")),
("SDI, o programa", F("sdi", []) + F("reagan", [])), ("NORAD, o comando", F("pentagono", [])), ("E KH onze", F("kh11", [])),
# A ARMADILHA
("A conexão vinha de longe", Dc("fig1")), ("E às vezes escolhia senhas em alemão", Dc("alemao")),
("O rastro passou por uma rede", Dc("bremen")), ("Mas o invasor entrava e saía", F("modem", COMP[:1])),
("Foi aí que Stoll criou uma isca", Dc("isca")), ("Ele escreveu arquivos falsos", Dc("isca")),
("Tudo inventado", Dc("inventado")), ("O invasor achou os arquivos", Dc("hora")),
("Foi o tempo que os técnicos", Dc("fig2")), ("A ligação foi rastreada", F("hannover", [])),
("Stoll conta que comemorou", Dc("milkshake")), ("Meses depois, chegou ao laboratório", Dc("carta")),
("A informação tinha saído", Dc("fig1")), ("Para Stoll, aquilo só tinha um nome", Dc("espionagem")),
# O GAROTO QUE QUERIA SAIR
("Enquanto Stoll caçava Markus Hess", KOCH), ("Em abril de mil novecentos e oitenta e seis aconteceu", F("chernobyl", [])),
("Segundo o relato que virou livro", F("chernobyl", COMP[:1])), ("Em fevereiro de mil novecentos e oitenta e sete", NOITE[:1]),
("Em junho daquele ano", F("hannover", [])), ("Em mil novecentos e oitenta e oito, Karl estava", KOCH),
("entraria ao vivo no computador", F("julich", COMP[:1])), ("A notícia chegou à polícia", NOITE[1:2]),
("Na Alemanha Ocidental existia uma anistia", MURO[3:4]), ("Em julho de mil novecentos e oitenta e oito", F("koch_r", KOCH)),
("Foi o depoimento dos dois", Dc("fig2")), ("Karl passou meses sendo interrogado", KOCH),
# A NOITE DE DOIS DE MARÇO
("A polícia fez buscas em Hannover", NOITE[:1]), ("Na mesma noite, a televisão", NOITE[2:3]),
("Chamou o caso de o maior escândalo", F("guillaume", F("brandt", []))), ("As notícias falavam em invasões", Fs("losalamos", "pentagono")),
("Quatro dias depois, a revista", KOCH), ("Karl não estava preso", F("koch_r", KOCH)),
("Mas agora todo mundo sabia", KOCH),
# O ÚLTIMO ALMOÇO
("Nos últimos meses de vida", F("hannover", [])), ("ele saiu do trabalho no carro", MATA[:1]),
("No fim da tarde, o empregador", NOITE[:1]), ("Uma semana depois, num bosque", F("gifhorn", []) + MATA[1:2]),
("Segundo os relatos da época", MATA[2:3]), ("A conclusão oficial foi que nenhuma", MATA[3:4]),
("Uma publicação de hackers", F("piramide", [])),
# O NÚMERO VINTE E TRÊS
("Karl nasceu em mil novecentos e sessenta e cinco", KOCH), ("Semanas depois, a Der Spiegel", F("piramide", [])),
("Na internet circulam detalhes", MATA[:1]), ("Por que a principal testemunha", F("koch_r", KOCH)),
("Quem duvida da versão oficial", F("kgb", NOITE[:1])), ("Quem aceita a versão oficial", MATA[1:2]),
# O QUE DÁ PARA AFIRMAR
("Em fevereiro de mil novecentos e noventa", F("celle", [])), ("Clifford Stoll viajou", STOLL),
("Stoll transformou a caçada", STOLL), ("É fato que um grupo de hackers", F("kgb", MURO[:1])),
("É fato que um astrônomo", Dc("agosto")), ("É fato que Karl Koch acreditava", KOCH),
("Karl Koch passou a vida procurando", F("koch_r", KOCH)), ("E a última coisa que ele deixou", MATA[:1]),
]
R = [(s, p) for s, p in R if p]
