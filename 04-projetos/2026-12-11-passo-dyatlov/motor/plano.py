"""Plano do vídeo sobre o Passo Dyatlov: a decisão de 28/05/1959 lida página por página.

Documento: processo criminal do caso Dyatlov, volume 1 (Arquivo Estatal da Região de Sverdlovsk), páginas no
Wikimedia Commons, domínio público: folhas 1, 301, 340, 370 e a decisão final 384–387. Trechos marcados com o texto
lido por OCR em russo (tesseract rus) em /home/user/mk/dyatlov/caixas.json.
Fotos e mapas: Wikimedia Commons, licença conferida em docs/LISTA.md. Nenhuma imagem gerada por IA.
Filmes: Exército dos EUA / National Archives (archive.org), domínio público: Avalanche Hazards I e II (1965),
Big Picture: Cold Weather and Mountain School, Ski Safety (1942), Winter War (1959). São ilustrativos: nenhum deles
mostra o grupo Dyatlov, e o aviso de abertura diz isso. As fotos do grupo e dos corpos NÃO entram.
"""
import json, pathlib

K = pathlib.Path("/home/user/mk/dyatlov"); FT = K / "fotos"; DC = K / "docs"
_c = json.load(open(K / "cenas.json"))
CENAS = {k: _c[k] for k in ("Aval1", "Aval2", "MountSchool", "SkiSafety", "WinterWar")}
RAW = {k: K / "raw" / f"{k}.mp4" for k in CENAS}
AR = {k: 4 / 3 for k in CENAS}; PRE = {}
def C(k, *ts): return [("clip", k, t + 1.0) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]

# ---------- filmes (tempos = início da cena em cenas.json; conferidos na folha de contato) ----------
SERRA = C("Aval1", 40, 291, 360, 321, 1039, 48, 70, 652)                   # montanhas e vales nevados, sem gente
AVAL = C("Aval1", 81, 133, 181, 382, 434, 479, 527, 545, 557, 602, 1041, 1062)   # avalanches e encostas
PLACA = C("Aval1", 191, 1071, 224) + C("Aval2", 1055, 1073, 966)           # neve solta, blocos, trilho de neve
CURVA = C("Aval1", 238, 250)                                             # desenho da encosta côncava/convexa
ESQUI = C("Aval2", 19, 229, 418, 455, 576, 725, 1599) + C("MountSchool", 1612)   # gente esquiando ao longe
TEMP = C("SkiSafety", 1197, 1205, 1209, 1227, 1321) + C("Aval1", 662)      # nevasca, vento
BARR = C("Aval2", 88, 93) + C("MountSchool", 165) + C("SkiSafety", 768, 1523, 1475)   # barracas na neve
BUSCA = C("Aval1", 892, 895, 905, 1028) + C("Aval2", 1122, 1150, 1170) + C("MountSchool", 906, 940)
HELI = C("MountSchool", 1358, 1367, 1386, 1322, 955) + C("WinterWar", 977, 1017)
MAPA = C("MountSchool", 1285, 1403)
MATA = C("Aval2", 199, 1599) + C("MountSchool", 632, 594, 360)
PEGADA = C("Aval2", 305, 395, 491) + C("MountSchool", 1066, 1615)
JORNAL = C("WinterWar", 70, 152, 123)

# ---------- documento: processo Dyatlov, vol. 1 ----------
PROC = "Processo do caso Dyatlov, vol. 1"
CX = json.load(open(K / "caixas.json"))
def pad(b): return [b[0] - 8, b[1] - 4, b[2] + 10, b[3] + 5]
def pg(n): return str(DC / f"Dyatlov.Volume_1.Page_{n}.jpg")
DATA = {384: "28/05/1959", 385: "28/05/1959", 386: "28/05/1959", 387: "28/05/1959", 370: "18/05/1959", 301: "16/03/1959"}
def fl(k): n, cx = CX[k]; return (pg(n), [pad(b) for b in cx], None, f"{PROC}, folha {n} · {DATA[n]}")
def flp(n, fy=0.4, larg=0.95, data=""): return (pg(n), None, (0.5, fy, larg), f"{PROC}, folha {n}{' · ' + data if data else ''}")
D = {k: fl(k) for k in CX}
D.update({"f384": flp(384, 0.25, 0.9, "28/05/1959"), "f385": flp(385, 0.4), "f386": flp(386, 0.4), "f387": flp(387, 0.35, 0.9),
          "f1": flp(1, 0.3, 0.9, "26/02/1959"), "f340": flp(340, 0.3, 0.9, "30/04/1959"), "f370": flp(370, 0.3, 0.9, "18/05/1959"),
          "capa_proc": (str(DC / "Dyatlov.Volume_1.Original_cover.jpg"), None, (0.5, 0.45, 0.9), f"{PROC}, capa original · 1959")})

# ---------- fotos e mapas (licença em docs/LISTA.md) ----------
def foto(arq, fy=0.45, larg=0.95, fonte="", cx=0.5): return (str(FT / arq), None, (cx, fy, larg), fonte)
FOTOS_D = {
    "barraca": foto("barraca.jpg", 0.5, 0.95, "A barraca como foi encontrada, 26/02/1959 · domínio público"),
    "barraca_z": foto("barraca.jpg", 0.42, 0.55, "A barraca como foi encontrada, 26/02/1959 · domínio público"),
    "mapa_rota": foto("mapa_fancy.png", 0.5, 0.95, "Barraca, cedro e barranco · mapa: Wikimedia Commons · CC BY 2.5"),
    "mapa_cedro": foto("mapa_fancy.png", 0.4, 0.5, "Barraca, cedro e barranco · mapa: Wikimedia Commons · CC BY 2.5", cx=0.62),
    "mapa_barraca": foto("mapa_barraca.png", 0.45, 0.95, "Local da barraca na encosta · mapa: Wikimedia Commons · CC BY-SA 4.0"),
    "mapa_aval": foto("mapa_aval.png", 0.45, 0.95, "Inclinação da encosta perto da barraca · mapa: Wikimedia Commons · CC BY-SA 4.0"),
    "auspia": foto("auspia.jpg", 0.5, 0.95, "Vale do rio Auspiya, 2015 · Wikimedia Commons · CC BY-SA 4.0"),
    "modelo3d": foto("modelo3d.png", 0.5, 0.95, "Modelo 3D do passo · Wikimedia Commons · CC BY-SA 4.0"),
    "placa": foto("placa.jpg", 0.45, 0.9, "Placa em memória do grupo · Wikimedia Commons"),
}
D.update({k: x for k, x in FOTOS_D.items() if pathlib.Path(x[0]).exists()})
FOTOS = {}
def F(k, reserva): return Dc(k) if k in D else reserva
def Fs(*ks): return [x for k in ks for x in F(k, [])]

TITULO = ("PASSO DYATLOV", "o documento de 1959", ("doc", "f387"))

T_ = {"ABERTURA": "vermelho", "DEZ ESQUIADORES": "azul", "A ÚLTIMA FOTO": "ambar", "A BARRACA": "azul",
      "O CEDRO": "petroleo", "O BARRANCO": "vermelho", "O QUE O DOCUMENTO DIZ": "ambar",
      "O QUE O DOCUMENTO NÃO DIZ": "vermelho", "AS EXPLICAÇÕES": "verde", "A REABERTURA": "azul",
      "A PLACA DE NEVE": "petroleo", "O QUE DÁ PARA AFIRMAR": "ambar"}
NOMES_CAP = {k: k for k in T_}

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
# neve + tom forte de um canal só vira mancha de cor (teste de 11/12): os filmes vão em preto e branco frio
GRADE = ["hue=s=0", "curves=all='0/0 0.25/0.18 0.75/0.70 1/0.86'", "eq=contrast=1.18:gamma=0.95", "colorchannelmixer=rr=0.88:gg=0.96:bb=1.08"]
ESTILO = dict(cinema=True, tint=T_, grade_filme=GRADE, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.0,
              cama=-24, golpe=-3, lufs=-16.0, voz_original=True,
              trilha=[(_M / "piano-horror-francisco-alvear.mp3", "ABERTURA", -16),
                      (_M / "tapis-eugenio-mininni.mp3", "DEZ ESQUIADORES", -19),
                      (_M / "echoes-andrew-ev.mp3", "A BARRACA", -16),
                      (_M / "piano-horror-francisco-alvear.mp3", "O BARRANCO", -17),
                      (_M / "tapis-eugenio-mininni.mp3", "O QUE O DOCUMENTO DIZ", -19),
                      (_M / "echoes-andrew-ev.mp3", "O QUE O DOCUMENTO NÃO DIZ", -16),
                      (_M / "tapis-eugenio-mininni.mp3", "A REABERTURA", -19),
                      (_M / "echoes-andrew-ev.mp3", "A PLACA DE NEVE", -16),
                      (_M / "piano-horror-francisco-alvear.mp3", "O QUE DÁ PARA AFIRMAR", -17)])
AVISO = "DOCUMENTOS ORIGINAIS · FILMES DE ARQUIVO PÚBLICO ILUSTRATIVOS"

KEY = [("Vinte e oito de maio de mil novecentos e cinquenta e nove", "28/05/1959"), ("a trinta graus abaixo de zero", "−30 °C"),
       ("No dia vinte e três de janeiro", "23/01/1959"), ("Mais de trezentos quilômetros", "+300 KM"),
       ("categoria três", "CATEGORIA III"), ("No dia vinte e oito de janeiro", "28/01/1959"),
       ("às três horas da tarde", "15:00"), ("uns quinhentos metros para a esquerda", "500 M"),
       ("altura mil e setenta e nove", "ALTURA 1079"), ("entre vinte e cinco e trinta graus", "−25 A −30 °C"),
       ("umas cinco da tarde", "~17:00"), ("telegrama no dia doze de fevereiro", "12/02/1959"),
       ("No dia vinte, saiu", "20/02/1959"), ("No dia vinte e seis de fevereiro", "26/02/1959"),
       ("oito ou nove pessoas", "8–9 PESSOAS"), ("A um quilômetro e meio da barraca", "1,5 KM"),
       ("a trezentos metros da fogueira", "300 M"), ("Cento e oitenta metros acima", "+180 M"),
       ("Cento e cinquenta metros depois", "+150 M"), ("marcava oito e quarenta e cinco", "8:45"),
       ("cinco e trinta e um", "5:31"), ("No dia quatro de maio", "04/05/1959"),
       ("a setenta e cinco metros da fogueira", "75 M"), ("quatro metros de neve", "4 M DE NEVE"),
       ("cinco costelas quebradas", "5 COSTELAS"), ("fratura no crânio de sete centímetros", "7 CM"),
       ("no dia vinte e oito de maio, o promotor", "28/05/1959"), ("a cem quilômetros dali", "~100 KM"),
       ("Chelyabinsk quarenta", "CHELYABINSK-40"), ("em dezessete de fevereiro", "17/02 · 31/03"),
       ("Mas em mil novecentos e noventa", "1990"), ("em fevereiro de dois mil e dezenove", "FEV/2019"),
       ("Em onze de julho de dois mil e vinte", "11/07/2020"), ("Em janeiro de dois mil e vinte e um", "JAN/2021"),
       ("Em mil novecentos e sessenta e três", "1963")]
LISTA = [("O chefe era Igor", "IGOR DYATLOV"), ("Zina Kolmogorova, Lyudmila", "ZINA KOLMOGOROVA"),
         ("Lyudmila Dubinina, Yuri Doroshenko", "LYUDMILA DUBININA"), ("Yuri Doroshenko, Alexander", "YURI DOROSHENKO"),
         ("Alexander Kolevatov e Yuri Yudin", "ALEXANDER KOLEVATOV"), ("Yuri Yudin, também", "YURI YUDIN"),
         ("Rustem Slobodin, Yuri", "RUSTEM SLOBODIN"), ("Yuri Krivonischenko e Nikolai", "YURI KRIVONISCHENKO"),
         ("Nikolai Thibeaux-Brignolle, jovens", "NIKOLAI THIBEAUX-BRIGNOLLE"), ("E Semyon Zolotaryov, de trinta", "SEMYON ZOLOTARYOV")]
CARDS = [("Que força foi essa, o documento não diz.", "QUE FORÇA?", "vermelho"),
         ("Eles não saíram pela porta.", "POR DENTRO", "vermelho"),
         ("Mas os outros três, não.", "3 FRATURAS", "vermelho"),
         ("A decisão final não menciona a radiação.", "RADIAÇÃO", "amarelo"),
         ("O caso está encerrado.", "ENCERRADO", "branco"),
         ("Mas os próprios autores dizem que isso não é prova.", "NÃO É PROVA", "branco")]

BARRACA = F("barraca", BARR[:1]); BZ = F("barraca_z", BARRACA)
POOL = {   # rostos de pessoas só entram por regra
    "ABERTURA": SERRA[:3] + TEMP[:2] + AVAL[:2],
    "DEZ ESQUIADORES": ESQUI + SERRA[3:6],
    "A ÚLTIMA FOTO": ESQUI[2:] + SERRA + TEMP[:2] + Fs("auspia"),
    "A BARRACA": BUSCA + HELI[:3] + BARR + PEGADA,
    "O CEDRO": MATA + TEMP + PEGADA[:2] + Fs("mapa_rota"),
    "O BARRANCO": MATA + SERRA[:3] + TEMP[2:4],
    "O QUE O DOCUMENTO DIZ": Dc("f384", "f387") + SERRA + MATA[:2],
    "O QUE O DOCUMENTO NÃO DIZ": Dc("f370", "f340") + SERRA + TEMP + JORNAL[:1],
    "AS EXPLICAÇÕES": AVAL + SERRA + TEMP,
    "A REABERTURA": Dc("f387", "f1") + SERRA + AVAL[:4],
    "A PLACA DE NEVE": PLACA + AVAL + CURVA + Fs("mapa_aval"),
    "O QUE DÁ PARA AFIRMAR": SERRA + Fs("modelo3d", "mapa_rota") + MATA[:2] + TEMP[:2],
}

R = [
# ABERTURA
("Vinte e oito de maio de mil novecentos", SERRA[:1]), ("Sverdlovsk, União Soviética", F("capa_proc", SERRA[1:2])),
("Um promotor assina um documento", Dc("assina")), ("É a decisão que encerra", Dc("decisao")),
("Na última página, ele diz", Dc("forca")), ("Mas ele conta outras coisas", Dc("f385")),
("Que a barraca do grupo foi cortada", BZ), ("Que eles saíram para a neve", TEMP[:1] + PEGADA[:1]),
("E que três deles tinham fraturas", Dc("fraturas")), ("Nesse vídeo eu vou ler esse documento", Dc("f384", "f387")),
("Vou mostrar o que ele diz", Dc("f370") + AVAL[:1]),
# DEZ ESQUIADORES
("No dia vinte e três de janeiro", Dc("dez") + SERRA[3:4]), ("Eram estudantes e ex-alunos", ESQUI[:1]),
("O chefe era Igor", ESQUI[1:2]), ("Com ele estavam Zina", Dc("grupo")), ("Rustem Slobodin, Yuri Krivonischenko e Nikolai", Dc("grupo")),
("E Semyon Zolotaryov, de trinta", ESQUI[2:3]), ("O plano era atravessar", MAPA[:1] + SERRA[4:5]),
("Mais de trezentos quilômetros", ESQUI[3:4]), ("Era uma travessia de categoria", SERRA[5:6]),
("O documento de mil novecentos e cinquenta e nove diz que todos", Dc("preparo")),
("No dia vinte e oito de janeiro, num povoado", SERRA[6:7]), ("Yuri Yudin estava com dor", Dc("yudin")),
("Ele foi o único dos dez", ESQUI[4:5]),
# A ÚLTIMA FOTO
("Os outros nove seguiram", ESQUI[5:6]), ("Os diários e as fotos", ESQUI[6:7]),
("No dia trinta e um, tentaram", TEMP[1:2]), ("No dia primeiro de fevereiro, deixaram", F("auspia", SERRA[:1])),
("E aqui o documento faz a primeira", Dc("f384")), ("Diz que Dyatlov, como chefe", Dc("erro1")), ("o grupo só começou a subida", Dc("erro1")),
("Depois vem o segundo erro", Dc("erro2")), ("Pelas marcas dos esquis", Dc("erro2")),
("Em vez de chegar ao passo", F("mapa_barraca", SERRA[2:3]) + F("modelo3d", [])), ("O vento era forte", TEMP[2:3]),
("Dyatlov decidiu armar a barraca", BARR[:1] + BARR[1:2]), ("Uma das câmeras guardou", Dc("foto")),
("Ela mostra a neve sendo cavada", BARR[2:3]), ("Pela exposição do filme", Dc("foto")), ("umas cinco da tarde", Dc("foto")),
("Depois dessa foto, não existe", Dc("nada")),
# A BARRACA
("O grupo devia mandar um telegrama", Dc("telegrama")), ("O telegrama não chegou", SERRA[:1]),
("Os amigos e as famílias", Dc("busca")), ("No dia vinte, saiu o primeiro", BUSCA[:1] + ESQUI[:1]),
("Depois vieram outros, com soldados", HELI[:2]), ("No dia vinte e seis de fevereiro, os voluntários", F("f1", []) + BARRACA),
("Ela estava armada do jeito certo", BARRACA), ("Dentro, estavam os cobertores", BZ + Dc("achada")),
("O documento diz que a barraca foi deixada", Dc("repente")), ("E a perícia descobriu", Dc("cortada")),
("O lado da barraca onde eles dormiam", Dc("corte")), ("Abriram a parede com faca", BZ),
("Na neve, abaixo da barraca", Dc("pegadas")), ("Algumas eram de meia", PEGADA[:1]), ("Outras eram quase de pé descalço", PEGADA[1:2]),
("As trilhas andavam juntas", Dc("pegadas")), ("Não era gente correndo", PEGADA[2:3]), ("Era um grupo descendo junto", ESQUI[:1]),
("Perto da mata, as pegadas sumiam", MATA[:1]), ("E o documento faz questão de dizer", Dc("semluta")), ("nem na barraca nem perto dela", Dc("semluta")),
# O CEDRO
("A um quilômetro e meio da barraca", F("mapa_rota", []) + Dc("fogueira")), ("Ao lado dela estavam Yuri", MATA[1:2]),
("Depois, a busca encontrou mais três", Dc("linha")), ("Igor Dyatlov estava a trezentos", F("mapa_cedro", MATA[2:3]) + Dc("linha")),
("Cento e oitenta metros acima", PEGADA[3:4]), ("Cento e cinquenta metros depois", TEMP[3:4]),
("Os dois estavam de bruços", Dc("posicao")), ("Segundo o documento, a posição", Dc("posicao")),
("Nos bolsos, ainda tinham", Dc("bolsos")), ("O relógio de Slobodin", Dc("relogios")), ("O de Dyatlov, cinco", Dc("relogios")),
("O laudo concluiu que os cinco", Dc("frio")), ("Slobodin tinha uma fissura", Dc("frio")),
("Faltavam quatro pessoas", MATA[3:4]), ("A neve era tanta", TEMP[4:5]),
# O BARRANCO
("No dia quatro de maio, com o degelo", Dc("barranco")), ("Estavam num barranco", F("mapa_cedro", MATA[:1])),
("Eram Lyudmila Dubinina, Semyon", Dc("barranco")), ("Com eles estavam as calças", Dc("roupas")),
("As roupas tinham cortes retos", Dc("roupas")), ("Foram tiradas depois", MATA[4:5]),
("O casaco e o gorro de Lyudmila", Dc("lyuda")), ("O pé dela, sem sapato", Dc("lyuda")), ("Perto deles, a faca", Dc("faca")),
("Kolevatov morreu de frio", MATA[1:2]), ("Lyudmila tinha as costelas", Dc("fraturas")),
("Zolotaryov tinha cinco costelas", Dc("fraturas2")), ("Thibeaux-Brignolle tinha uma fratura", Dc("fraturas2")),
("Segundo o legista, Boris", SERRA[:1]), ("E quase não havia marca", Dc("forca_full")), ("Foi aqui que o caso deixou", TEMP[:1]),
# O QUE O DOCUMENTO DIZ
("Três semanas depois, no dia vinte e oito de maio", Dc("decisao")), ("O documento diz que a investigação não encontrou", Dc("ninguem")),
("Fala do povo mansi", Dc("mansi")), ("Diz que eles são amigáveis", Dc("mansi") + SERRA[1:2]),
("Diz que nenhum corpo tinha sinal", Dc("forca_full")), ("E conclui que a causa foi", Dc("forca")),
("O documento ainda registra uma punição", Dc("punicao")), ("O partido comunista de Sverdlovsk", Dc("punicao")),
("O chefe do clube esportivo", Dc("punicao")), ("Mas, logo na frase seguinte", Dc("semcrime")), ("E que não havia crime", Dc("encerra")),
("Os papéis foram guardados", F("capa_proc", Dc("f387"))),
# O QUE O DOCUMENTO NÃO DIZ
("O processo tinha mais coisas", Dc("f340")), ("Uma delas é um laudo de radiação", Dc("radiacao")),
("As roupas foram mandadas", Dc("radiacao2")), ("O radiologista encontrou", Dc("radiacao2")), ("A contaminação saía com água", SERRA[2:3]),
("Lembra do Yuri Krivonischenko", Dc("grupo")), ("Ele trabalhava numa cidade fechada", SERRA[3:4]),
("Ela também não fala do rosto", MATA[:1]), ("Segundo os laudos, Lyudmila e Zolotaryov", TEMP[:1]),
("O legista achou que isso", SERRA[4:5]), ("Os quatro ficaram três meses", MATA[2:3]),
("E ela não fala das luzes", SERRA[5:6]), ("Na região, outras pessoas disseram", TEMP[5:6]),
("As datas batem com testes", HELI[5:6]), ("Não há relato confiável", SERRA[6:7]),
("Mas em mil novecentos e noventa", JORNAL[:1] + JORNAL[1:2]), ("E disse que tinha sido pressionado", JORNAL[2:3]),
# AS EXPLICAÇÕES
("Com o fim da União Soviética", Dc("capa_proc")), ("A primeira suspeita, na época", Dc("mansi")),
("só havia as pegadas do grupo", Dc("semluta")), ("Outra explicação diz que o exército", HELI[5:7]),
("Mas nenhum documento que comprove", SERRA[:1]), ("Outra fala de um som grave", TEMP[:2]),
("Outra fala de um vento muito forte", TEMP[2:4]), ("uma avalanche.", AVAL[:1]),
("O problema é que os voluntários", BUSCA[:1]), ("A barraca estava em pé", BARRACA), ("As pegadas desciam devagar", Dc("pegadas")),
# A REABERTURA
("Sessenta anos depois", Dc("f387")), ("As famílias e o público nunca", Dc("forca")),
("avalanche, uma placa de neve", AVAL[1:2] + PLACA[:1] + TEMP[:1]), ("Uma avalanche, junto com", AVAL[2:3]),
("Foi uma luta heroica", ESQUI[:1]), ("Mas eles não tinham chance", TEMP[1:2]),
("Os parentes e a fundação", SERRA[1:2]), ("Quatro meses depois, Kuryakov", JORNAL[1:2]),
# A PLACA DE NEVE
("Em janeiro de dois mil e vinte e um", F("modelo3d", SERRA[:1])), ("Johan Gaume e Alexander Puzrin", Dc("foto")),
("a última foto, com o grupo cavando", BARR[2:3]), ("Ao cavar a encosta", CURVA[:1] + F("mapa_aval", [])),
("Durante a noite, o vento", TEMP[:1]), ("Horas depois, uma placa de neve", PLACA[:2]),
("Não foi uma avalanche grande", PLACA[2:3]), ("Foi pequena o bastante", BUSCA[1:2]),
("Para testar, os pesquisadores", CURVA[1:2]), ("A pancada de um bloco", PLACA[3:5]),
("O grupo então teria cortado", BZ + MATA[:1]), ("Mas os próprios autores", SERRA[:1]),
("O estudo mostra que a explicação", AVAL[3:4]),
# O QUE DÁ PARA AFIRMAR
("Então, o que dá para afirmar", Dc("f384")), ("Que nove pessoas saíram da barraca", BZ),
("Que desceram juntas, sem sapato", F("mapa_rota", MATA[:1])), ("Que três delas tentaram voltar", Dc("linha")),
("Que três tinham fraturas graves", Dc("fraturas2")), ("E que a decisão de mil novecentos", Dc("f387")),
("Ela nunca disse o que foi a força", Dc("forca")), ("Em mil novecentos e sessenta e três", F("placa", SERRA[1:2])),
("O passo ao lado leva", F("modelo3d", SERRA[2:3])), ("Passo Dyatlov.", SERRA[:1]),
("E Yuri Yudin, o único que voltou", SERRA[3:4] + TEMP[:1]),
]
R = [(s, p) for s, p in R if p]
