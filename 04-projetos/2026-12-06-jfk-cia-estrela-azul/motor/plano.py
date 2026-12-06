"""Plano do vídeo longo do JFK (narração DarkPlanner, 24:45, 368 frases).

Documentos: relatório da força-tarefa da Câmara dos EUA (30/11/2026), páginas a 200 dpi em /home/user/mk/jfk/rel,
com os trechos grifados achados por /home/user/mk/jfk/acha.py; originais da CIA, do Departamento de Justiça e do
Departamento de Estado em /home/user/mk/jfk/docs-png (fontes em docs/LISTA.md). Fotos: obras do governo dos EUA.
Filmagens: "Years of Lightning, Day of Drums" (USIA, 1964), Internet Archive gov.ntis.ava11312vnb1, domínio público.
Nenhuma imagem gerada por IA. Sem Zapruder e sem fotos de agência.
"""
import json, pathlib

B = pathlib.Path("/home/user/mk/jfk"); REL = B / "rel"; G = B / "docs-png"; I = B / "img"; FILM = B / "film"
def C(k, *ts): return [("clip", k, t) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]
def Fo(*ks): return [("foto", k) for k in ks]

# ---------- filme da USIA (1964), cortado em trechos 700×466 ----------
CLIPS = ["inaug", "wh", "close", "camara", "funeral1", "lbj", "funeral2", "cuba", "funeral3", "dallas", "enterro"]
RAW, CENAS, AR = {}, {}, {}
for k in CLIPS:
    f = FILM / f"{k}.mp4"; RAW[k] = f; AR[k] = 700 / 466
    cuts = FILM / f"{k}.cuts"; dur = FILM / f"{k}.dur"
    d = float(dur.read_text()) if dur.exists() else 200.0
    cs = [float(x) for x in cuts.read_text().split()] if cuts.exists() else []
    CENAS[k] = [0.0] + [x for x in cs if 0 < x < d] + [d]
PRE = {}

RUA_DC = C("inaug", 13); MULTIDAO = C("inaug", 75, 190); CAPITOLIO = C("inaug", 40); POSSE = C("inaug", 95)
DISCURSO = C("inaug", 140, 165); CASA_BRANCA = C("wh", 25, 50); NOITE_DC = C("wh", 108); JANELA = C("wh", 82)
CASAL = C("wh", 96); CLOSE = C("close", 6, 38, 55, 68); CAIXAO = C("camara", 20, 138); CAPITOLIO2 = C("camara", 62)
LUTO = C("camara", 105, 120); BANDEIRA = C("camara", 145); CAVALOS = C("funeral1", 108, 182); AEREO = C("funeral1", 216, 232)
ROBERT = C("funeral1", 60); MEIO_MASTRO = C("funeral1", 237); CHEFES = C("funeral2", 95, 125); CARRETA = C("funeral2", 52)
LBJ = C("lbj", 16); TV = C("lbj", 21)
CASTRO = C("cuba", 12, 30); TV_CUBA = C("cuba", 70, 110); MOSCOU = C("cuba", 130); PENSATIVO = C("cuba", 185)
MISSEIS = C("cuba", 198); NAVIOS = C("cuba", 250, 300); MARINHA = C("cuba", 230)
LOVE_FIELD = C("dallas", 33); CARREATA = C("dallas", 68, 95); POVO_DALLAS = C("dallas", 105); TRISTEZA = C("dallas", 150)
TIROS = C("dallas", 123, 128); JORNAL = C("dallas", 162, 190); CHAMA = C("enterro", 222); NEVE = C("enterro", 205)

# ---------- documentos (caixas de marca-texto em pixels da imagem) ----------
RF = "Relatório da força-tarefa da Câmara dos EUA, 30/11/2026"
def r(p, caixas, foco=None): return (str(REL / f"p{p:02d}.jpg"), caixas, foco, f"{RF}, p. {p}")
KZ = (str(G / "katzenbach-1963-11-25.jpg"), "Memorando de Nicholas Katzenbach a Bill Moyers, 25/11/1963 · Departamento de Justiça dos EUA")
D1 = str(G / "cia-1035-960-p1.jpg"); D2 = str(G / "cia-1035-960-p2.jpg"); F1035 = "CIA, despacho 1035-960, 01/04/1967 (C00352448)"
JA = str(G / "joannides-1963-01-17.jpg"); JP = str(G / "joannides-1963-01-23-permit.jpg")
FJA = "CIA, memorando de 17/01/1963 (C07176723, liberado em 2025)"; FJP = "CIA, memorando de 23/01/1963 (C07172804, liberado em 2025)"
FDI = "Departamento de Estado dos EUA · National Security Archive (Universidade George Washington)"
D = {
    # relatório da Câmara
    "capa":        (str(G / "relatorio-capa.jpg"), None, (0.5, 0.30, 0.85), RF),
    "r01_eo":      r(1, [[632, 1801, 1532, 1874]]),
    "r06_paginas": r(6, [[1192, 1530, 1493, 1567], [200, 1588, 759, 1625]]),
    "r10_cpf":     r(10, [[617, 202, 1455, 239], [200, 259, 315, 296]]),
    "r10_curtis":  r(10, [[300, 719, 930, 756]]),
    "r10_hardway": r(10, [[300, 1333, 1449, 1370]]),
    "r15_public":  r(15, [[781, 566, 1437, 603], [200, 624, 317, 661]]),
    "r15_specul":  r(15, [[1181, 624, 1435, 661], [200, 681, 754, 718]]),
    "r15_dulles":  r(15, [[683, 1591, 1144, 1628]]),
    "r16_semcons": r(16, [[778, 489, 1492, 526], [200, 547, 1004, 584]]),
    "r16_1035":    r(16, [[399, 1226, 1332, 1263]]),
    "r16_helms":   r(16, [[708, 1298, 909, 1335]]),
    "r17_unknown": r(17, [[936, 950, 1486, 987], [200, 1007, 307, 1044]]),
    "r17_paris":   r(17, [[273, 873, 1179, 910]]),
    "r17_nyt":     r(17, [[1221, 1430, 1375, 1467], [200, 1487, 989, 1524]]),
    "r17_mexico":  r(17, [[836, 1295, 1013, 1332]]),
    "r21_consp":   r(21, [[1125, 957, 1474, 994], [200, 1015, 566, 1052]]),
    "r21_nas":     r(21, [[871, 1264, 1439, 1301]]),
    "r21_2029":    r(21, [[1100, 1610, 1432, 1647], [200, 1667, 267, 1704]]),
    "r22_robarge": r(22, [[868, 1953, 1231, 1990]]),
    "r23_benign":  r(23, [[681, 971, 934, 1008]]),
    "r26_47":      r(26, [[308, 1373, 1441, 1410]]),
    "r26_paris":   r(26, [[675, 1603, 1363, 1640], [200, 1661, 517, 1698]]),
    "r27_cabell":  r(27, [[516, 747, 1174, 784]]),
    "r27_witting": r(27, [[717, 805, 1224, 842]]),
    "r27_irmao":   r(27, [[612, 862, 1418, 899], [200, 920, 328, 957]]),
    "r28_west":    r(28, [[388, 331, 646, 368]]),
    "r28_memorias":r(28, [[494, 445, 1052, 482]]),
    "r28_surto":   r(28, [[1307, 747, 1422, 784], [200, 805, 416, 842]]),
    "r28_louco":   r(28, [[1352, 805, 1483, 842], [200, 862, 291, 899]]),
    "r28_mkultra": r(28, [[300, 1048, 913, 1085]]),
    "r29_angleton":r(29, [[1383, 1278, 1464, 1315], [200, 1336, 324, 1373]]),
    "r30_maturing":r(30, [[800, 202, 1032, 239]]),
    "r30_roman":   r(30, [[530, 561, 1411, 598]]),
    "r30_tres":    r(30, [[336, 1428, 1012, 1465]]),
    "r31_ht":      r(31, [[397, 1073, 589, 1110]]),
    "r31_lingual": r(31, [[1221, 1246, 1457, 1283], [200, 1303, 249, 1340]]),
    "r31_seis":    r(31, [[684, 1777, 1216, 1814]]),
    "r31_pergunta":r(31, [[300, 389, 1440, 426], [300, 428, 380, 465]]),
    "r31_nao":     r(31, [[300, 465, 547, 502]]),
    "r31_efron":   r(31, [[300, 503, 906, 540]]),
    "r31_correio": r(31, [[300, 618, 763, 655]]),
    "r32_minimal": r(32, [[300, 618, 739, 655]]),
    "r32_passo":   r(32, [[812, 1097, 1307, 1134]]),
    "r33_howard":  r(33, [[200, 661, 522, 698]]),
    "r33_jmwave":  r(33, [[1262, 777, 1414, 814], [200, 834, 804, 871]]),
    "r33_amspell": r(33, [[200, 1122, 645, 1159]]),
    "r33_obstruiu":r(33, [[967, 1582, 1397, 1619]]),
    "r34_carteira":r(34, [[484, 374, 1490, 411]]),
    "r34_semprova":r(34, [[300, 432, 1458, 468], [200, 489, 533, 526]]),
    "r36_clark":   r(36, [[898, 278, 1070, 315]]),
    "r36_ferida":  r(36, [[1012, 355, 1265, 392], [300, 393, 590, 430]]),
    "r38_36":      r(38, [[403, 1048, 1015, 1085]]),
    "r39_rfk":     r(39, [[581, 1120, 954, 1157]]),
    "r39_robert":  r(39, [[585, 1062, 803, 1099]]),
    # originais
    "kz_data":     (KZ[0], [[842, 250, 1200, 283], [708, 347, 1292, 380]], None, KZ[1]),
    "kz_public":   (KZ[0], [[750, 680, 1408, 713], [472, 712, 908, 745]], None, KZ[1]),
    "kz_specul":   (KZ[0], [[750, 868, 1488, 902], [472, 900, 658, 933]], None, KZ[1]),
    "kz_pag":      (KZ[0], None, (0.5, 0.35, 0.95), KZ[1]),
    "c1035_num":   (D1, [[536, 296, 1060, 340]], None, F1035),
    "c1035_titulo":(D1, [[200, 440, 920, 478]], None, F1035),
    "c1035_46":    (D1, [[1230, 1000, 1570, 1038], [200, 1036, 860, 1074]], None, F1035),
    "c1035_falso": (D1, [[200, 1560, 1280, 1602]], None, F1035),
    "c1035_alvo":  (D1, [[1280, 1562, 1570, 1602], [200, 1600, 1570, 1638], [200, 1636, 700, 1674]], None, F1035),
    "c1035_imprensa": (D2, [[690, 172, 1540, 204], [210, 204, 590, 236]], None, F1035),
    "c1035_ativos":(D2, [[240, 488, 1430, 520], [210, 520, 320, 552]], None, F1035),
    "ja_alias":    (JA, [[535, 672, 782, 700]], None, FJA),
    "ja_linha":    (JA, [[265, 551, 1092, 574]], None, FJA),
    "ja_advogado": (JA, [[540, 925, 645, 946]], None, FJA),
    "jp_carteira": (JP, [[368, 756, 1045, 782]], None, FJP),
    "jp_nome":     (JP, [[478, 510, 722, 533]], None, FJP),
    "di_0615":     (str(G / "dimona-1963-06-15-p1.jpg"), None, (0.5, 0.35, 0.90), "Telegrama 938, 15/06/1963 · " + FDI),
    "di_0819":     (str(G / "dimona-1963-08-19-p1.jpg"), None, (0.5, 0.35, 0.90), "Telegrama 204, 19/08/1963 · " + FDI),
    # fotos tratadas como documento (retrato vertical: o foco escolhe o rosto)
    "oswald":      (str(I / "oswald_v.jpg"), None, (0.5, 0.38, 0.95), "Lee Harvey Oswald, Polícia de Dallas, 1963 (domínio público)"),
    "kennedy":     (str(I / "kennedy_v.jpg"), None, (0.5, 0.38, 0.95), "John F. Kennedy, retrato oficial da Casa Branca (domínio público)"),
    "limo":        (str(I / "CE697-limusine.jpg"), None, (0.5, 0.5, 0.95), "Comissão Warren, prova CE 697 · Arquivo Nacional dos EUA"),
    "desfile":     (str(I / "CE698-desfile-main-street.jpg"), None, (0.5, 0.5, 0.95), "Comissão Warren, prova CE 698 · Arquivo Nacional dos EUA"),
    "desfile_pb":  (str(I / "CE698-pb-com-legenda.jpg"), None, (0.5, 0.5, 0.95), "Comissão Warren, prova CE 698 · Arquivo Nacional dos EUA"),
    "lovefield":   (str(I / "lovefield-ST-C420-51-63.jpg"), None, (0.5, 0.45, 0.95), "Love Field, 22/11/1963 · Cecil Stoughton, Casa Branca (domínio público)"),
    "dulles":      (str(I / "dulles.jpg"), None, (0.5, 0.35, 0.95), "Allen Dulles · governo dos EUA (domínio público)"),
    "ruby":        (str(I / "Jack_Ruby_1963_Mugshot.jpg"), None, (0.5, 0.45, 0.95), "Jack Ruby, ficha policial, 1963 (domínio público)"),
    "helms":       (str(I / "Richard_M_Helms.jpg"), None, (0.5, 0.40, 0.95), "Richard Helms · CIA (domínio público)"),
    "dealey":      (str(I / "Aerial_view_of_Dealey_Plaza,_CE876.jpg"), None, (0.5, 0.45, 0.95), "Praça Dealey, Comissão Warren, prova CE 876 (domínio público)"),
}
FOTOS = {}

TITULO = ("A CIA MENTIU SOBRE OSWALD", "O que os arquivos de 2025 provam", ("doc", "capa"))

T_ = {"ABERTURA": "vermelho", "DALLAS": "ambar", "O PÚBLICO PRECISA SE CONVENCER": "petroleo",
      "O HOMEM QUE A CIA NÃO CONHECIA": "azul", "AS RESPOSTAS DOS CHEFES": "petroleo", "HOWARD": "vermelho",
      "O PSIQUIATRA DE RUBY": "verde", "O PREFEITO DE DALLAS": "ambar", "A CABEÇA": "vermelho",
      "A GUERRA DA NARRATIVA": "azul", "AS OUTRAS TEORIAS": "ambar", "A ESTRELA AZUL": "petroleo",
      "POR QUE SÓ AGORA": "azul", "O QUE DÁ PARA AFIRMAR": "vermelho"}
NOMES_CAP = {k: k for k in T_}

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
ESTILO = dict(cinema=True, tint=T_, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.0,
              cama=-24, golpe=-3, lufs=-16.0,
              trilha=[(_M / "echoes-andrew-ev.mp3", "ABERTURA", -15),
                      (_M / "piano-horror-francisco-alvear.mp3", "O HOMEM QUE A CIA NÃO CONHECIA", -17),
                      (_M / "tapis-eugenio-mininni.mp3", "O PSIQUIATRA DE RUBY", -18),
                      (_M / "echoes-andrew-ev.mp3", "A GUERRA DA NARRATIVA", -16),
                      (_M / "piano-horror-francisco-alvear.mp3", "A ESTRELA AZUL", -17),
                      (_M / "echoes-andrew-ev.mp3", "O QUE DÁ PARA AFIRMAR", -15)])
AVISO = "DOCUMENTOS ORIGINAIS · FILME DA USIA (1964), DOMÍNIO PÚBLICO"

R = [
# ABERTURA
("Seis semanas antes de John Kennedy", Dc("r30_maturing") + CARREATA), ("O telegrama dizia", Dc("r30_maturing")),
("Depois do crime, a CIA passou décadas", Dc("oswald", "r17_unknown")), ("Esse telegrama só foi liberado", Dc("r30_maturing")),
("E ele não é o único.", JANELA), ("No dia trinta de novembro de dois mil e vinte e seis", Dc("capa", "r06_paginas")),
("A conclusão é direta:", CAPITOLIO), ("três chefes da CIA deram versões falsas", Dc("r30_tres")),
("Um deles usava um nome falso", Dc("ja_alias")), ("Em dois mil e vinte e cinco apareceu a carteira", Dc("jp_carteira")),
("E existe uma outra acusação", NOITE_DC), ("a de que Israel estaria por trás", Dc("di_0615")),
("Nesse vídeo eu vou mostrar", Dc("r31_nao") + CLOSE[:1]),
# DALLAS
("Sexta-feira, vinte e dois de novembro", Dc("lovefield")), ("Meio-dia e meia.", LOVE_FIELD),
("O carro aberto do presidente vira", CARREATA[:1] + Dc("dealey")), ("Kennedy está ao lado da mulher", Dc("limo")),
("Na frente, o governador", Dc("desfile")), ("Tiros.", TIROS[:1]), ("Kennedy é atingido", TIROS[1:]),
("Connally também é ferido.", Dc("desfile_pb")), ("O carro corre para o Hospital", CARREATA[1:]),
("Meia hora depois, o presidente", JORNAL[:1]), ("Em menos de duas horas", Dc("oswald")),
("Lee Harvey Oswald, vinte e quatro anos", Dc("oswald")), ("Ele também é acusado", POVO_DALLAS),
("Oswald nega tudo.", Dc("oswald")), ("Diz aos repórteres", JORNAL[1:]), ("Dois dias depois, no domingo", CAIXAO[:1]),
("Um dono de boate chamado Jack Ruby", Dc("ruby")), ("Oswald morre sem julgamento.", Dc("oswald")),
("Sem advogado.", LUTO[:1]), ("Sem ter contado", LUTO[1:]), ("E foi nesse vazio", CAPITOLIO2), ("E também a maior desconfiança.", MULTIDAO[:1]),
# O PÚBLICO PRECISA SE CONVENCER
("Vinte e cinco de novembro.", Dc("kz_data")), ("Dia do enterro de Kennedy.", CAVALOS), ("A investigação do FBI mal", CASA_BRANCA[:1]),
("Nesse dia, o vice-procurador-geral", Dc("kz_pag")), ("Está escrito assim:", Dc("kz_public")),
("o público precisa se convencer de que Oswald", Dc("kz_public", "r15_public")), ("E mais:", Dc("kz_specul")),
("a especulação sobre os motivos", Dc("kz_specul")), ("Esse papel só ficou público", Dc("kz_pag")),
("Para quem desconfia da versão oficial", Dc("r15_public")), ("O próprio Katzenbach explicou", MOSCOU),
("O relatório da Câmara registra", Dc("r15_specul")), ("O que aconteceu em seguida", AEREO[:1]),
("Johnson criou uma comissão", LBJ), ("Entre os sete membros estava Allen Dulles.", Dc("dulles")),
("Dulles tinha sido diretor da CIA", Dc("dulles", "r15_dulles")), ("Ou seja:", PENSATIVO),
("o homem que comandou a CIA por oito anos", Dc("r15_dulles")), ("Em setembro de mil novecentos e sessenta e quatro", Dc("r16_semcons")),
("Oswald agiu sozinho.", Dc("oswald")), ("Ruby agiu sozinho.", Dc("ruby")), ("Não houve conspiração.", Dc("r16_semcons")),
("Para chegar lá, a comissão dependeu", MOSCOU), ("Inclusive para saber quem era Oswald.", Dc("oswald")),
# O HOMEM QUE A CIA NÃO CONHECIA
("Em mil novecentos e sessenta e sete, um documento interno", Dc("r17_unknown")), ("Agora olha o que os arquivos", Dc("r06_paginas")),
("Outubro de mil novecentos e cinquenta e nove.", MOSCOU), ("Oswald, ex-fuzileiro naval", Dc("oswald") + MOSCOU),
("Poucos dias depois, o nome dele", Dc("r31_lingual")), ("Era a lista de um programa chamado HTLINGUAL", Dc("r31_ht")),
("O Senado concluiu", CAPITOLIO), ("Pelo menos seis cartas", Dc("r31_seis")),
("Ele mora em Minsk", MOSCOU), ("Em junho de mil novecentos e sessenta e dois", Dc("oswald")), ("Em dez dias, o oficial", Dc("r31_seis")),
("o FBI entrevista Oswald.", CASA_BRANCA[1:]), ("O relatório chega à contraespionagem", Dc("r29_angleton")),
("em Nova Orleans, Oswald distribui panfletos", CASTRO), ("É preso.", Dc("oswald")), ("A CIA é avisada.", JANELA),
("Oswald vai à Cidade do México", Dc("r17_mexico")), ("A CIA sabe em uma semana.", Dc("r17_mexico")),
("É aí que aparece o telegrama do começo", Dc("r30_maturing")), ("Ninguém nunca perguntou", Dc("r30_maturing")),
("Catorze e quinze de novembro", Dc("r30_roman")), ("Uma semana antes do crime.", LOVE_FIELD),
("Uma oficial chamada Jane Roman", Dc("r30_roman")), ("Os relatórios dizem que ele mora", Dc("dealey")),
("Nessa altura, Oswald já trabalhava", Dc("dealey", "desfile")), ("O arquivo da CIA sobre Oswald", Dc("r06_paginas")),
("Ele mostra mais de vinte funcionários", Dc("r32_passo")), ("O relatório da Câmara resume", Dc("r32_passo")),
("os chefes da CIA acompanharam Oswald", Dc("r32_passo") + Dc("oswald")), ("Uma quantidade desconhecida.", Dc("r17_unknown")),
# AS RESPOSTAS DOS CHEFES
("Então a CIA sabia muito.", JANELA), ("A pergunta seguinte é o que", CAPITOLIO2), ("Maio de mil novecentos e sessenta e quatro.", Dc("helms")),
("Richard Helms, o chefe das operações", Dc("helms", "r16_helms")), ("Diz que a informação da agência", Dc("r32_minimal")),
("Outubro de mil novecentos e setenta e oito.", CAPITOLIO), ("James Angleton, que chefiou", Dc("r29_angleton")),
("Esse trecho ficou tarjado", Dc("r31_pergunta")), ("O advogado pergunta:", Dc("r31_pergunta")),
("pelo que o senhor sabe, Oswald foi alvo", Dc("r31_pergunta")), ("Angleton responde:", Dc("r31_nao")), ("não.", Dc("r31_nao")),
("o senhor conhece Reuben Efron?", Dc("r31_efron")), ("Interceptação de correspondência.", Dc("r31_correio")),
("Reuben Efron era o vice", Dc("r31_ht")), ("Foi contratado pelo próprio Angleton.", Dc("r29_angleton")),
("Ou seja, Angleton sabia", Dc("r31_correio")), ("E tinha mais uma coisa que a CIA escondeu", CASTRO[:1]),
("os planos para matar Fidel Castro.", CASTRO[1:]), ("Desde o governo Eisenhower", CASTRO), ("A Comissão Warren nunca foi informada.", Dc("r16_semcons")),
("Isso só veio à tona em mil novecentos e setenta e cinco", CAPITOLIO), ("E um desses planos estava em andamento em Paris", Dc("r17_paris")),
("Enquanto Kennedy morria em Dallas", Dc("r17_paris") + TRISTEZA), ("Por que isso importa?", PENSATIVO),
("Porque Oswald tinha passado o ano", Dc("oswald")), ("Se Castro sabia", CASTRO[1:]), ("Ou se alguém dentro da guerra secreta", MISSEIS),
("A comissão não podia fazer", TV_CUBA[:1]),
# HOWARD
("Volta para agosto de mil novecentos e sessenta e três", Dc("oswald")), ("A briga na rua.", CASTRO[:1]),
("Os cubanos que enfrentaram Oswald", Dc("r33_amspell")), ("Jovens exilados", CASTRO), ("O que só se soube bem depois:", JANELA),
("o DRE era pago e dirigido pela CIA.", Dc("r33_amspell")), ("Na estação da agência em Miami", Dc("r33_amspell")),
("Esse responsável era George Joannides", Dc("r33_jmwave")), ("Os cubanos o conheciam por outro nome:", Dc("r33_howard")),
("Howard.", Dc("r33_howard")), ("Segundo o relatório da Câmara, a rede de Joannides", Dc("r33_jmwave")),
("E de novo em novembro", JORNAL), ("Agora pula quinze anos.", CAPITOLIO), ("A Câmara reabre a investigação", CAPITOLIO2),
("A CIA tira um homem da aposentadoria", Dc("r33_obstruiu")), ("Esse homem é George Joannides.", Dc("jp_nome")),
("Ele não conta a ninguém", Dc("r33_obstruiu")), ("Dan Hardway, que era investigador", Dc("r10_hardway")),
("Hardway disse aos deputados", Dc("r10_hardway")), ("Tinha ido falar de uma operação secreta", CAPITOLIO),
("Mil novecentos e noventa e oito.", JANELA), ("O conselho que revisava os arquivos", Dc("r33_howard")),
("existia um oficial chamado Howard", Dc("r33_howard")), ("A CIA responde que não tem informação", Dc("r33_howard")),
("Que duvida que ele fosse uma pessoa real.", NOITE_DC), ("Em dois mil e vinte e cinco saiu a ficha", Dc("ja_linha")),
("Dentro dela, um memorando", Dc("ja_linha")), ("Ele pede uma carteira de motorista", Dc("r34_carteira")),
("Howard Mark Gebler.", Dc("ja_alias")), ("Profissão declarada:", Dc("ja_advogado")), ("advogado.", Dc("ja_advogado")),
("Seis dias depois, a carteira", Dc("jp_carteira")), ("Quarenta e sete anos depois", Dc("jp_carteira")),
("Mas aqui é preciso cuidado", Dc("r34_semprova")), ("Ele diz, com estas palavras:", Dc("r34_semprova")),
("as provas não estabelecem", Dc("r34_semprova")), ("Nem que alguém da agência", Dc("r34_semprova")),
("O que os documentos mostram é envolvimento", Dc("r31_seis")), ("vigilância, contato por intermediários", Dc("r33_jmwave")),
("Não envolvimento no assassinato em si.", Dc("r34_semprova")), ("Toda conclusão oficial", Dc("r16_semcons")),
("E a palavra da CIA, nesse ponto, era falsa.", Dc("r30_tres")),
# O PSIQUIATRA DE RUBY
("Lembra de Jack Ruby", Dc("ruby")), ("Em abril de mil novecentos e sessenta e quatro, durante o julgamento", Dc("ruby")),
("O nome dele era Louis Jolyon West.", Dc("r28_west")), ("Ao sair, West disse", Dc("r28_surto")), ("Que estava positivamente louco", Dc("r28_louco")),
("Que Ruby via pessoas", Dc("ruby")), ("O que os repórteres não sabiam:", JANELA), ("West recebia dinheiro do MKULTRA", Dc("r28_mkultra")),
("Num memorando de catorze páginas", Dc("r28_memorias")), ("Com LSD e outras drogas", Dc("r28_memorias")),
("Não há documento dizendo", NOITE_DC), ("O que há é isto:", Dc("r28_mkultra")), ("o único homem que podia contar", Dc("ruby", "r28_louco")),
("Ruby morreu na prisão", Dc("ruby")),
# O PREFEITO DE DALLAS
("Os arquivos abertos nos últimos anos também mostram", Dc("r26_47")), ("Em mil novecentos e sessenta e um, um assessor", Dc("r26_47")),
("Em média, quarenta e sete por cento", Dc("r26_47")), ("Só na embaixada de Paris", Dc("r26_paris")),
("Esse memorando só saiu inteiro", Dc("r01_eo")), ("Outro arquivo, visto pelos investigadores", Dc("r27_cabell", "r27_witting")),
("E o irmão dele, Charles Cabell", Dc("r27_irmao")), ("Foi demitido por Kennedy", Dc("r27_irmao", "dulles")),
("Nada disso prova", POVO_DALLAS), ("Mas mostra o que a investigação", Dc("r16_semcons")),
("o presidente foi morto numa cidade", Dc("r27_witting") + CARREATA[:1]),
# A CABEÇA
("Agora o próprio tiro.", Dc("dealey")), ("A Comissão Warren concluiu que três disparos", Dc("dealey", "desfile")),
("E que uma única bala", Dc("limo")), ("Os críticos chamaram", Dc("desfile_pb")), ("Em maio de dois mil e vinte e cinco, a força-tarefa", Dc("r10_curtis")),
("Em mil novecentos e sessenta e três, ele era médico", Dc("r10_curtis")), ("Curtis contou que o chefe", Dc("r36_clark")),
("esse ferimento não é compatível", Dc("r36_ferida")), ("Um deputado perguntou:", CAPITOLIO2),
("o senhor não tem dúvida", Dc("r36_ferida")), ("Curtis respondeu:", Dc("r10_curtis")), ("E que isso não combina", Dc("r10_curtis")),
("Ferimento de saída atrás da cabeça", Dc("dealey")), ("O relatório da Câmara lista trinta e seis", Dc("r38_36")),
("Isso não é novo.", AEREO[1:]), ("Em mil novecentos e setenta e nove, o comitê", Dc("r21_consp")),
("Três anos depois, a Academia", Dc("r21_nas")), ("Então é justo dizer", PENSATIVO), ("a questão do tiro da frente", Dc("dealey")),
("As testemunhas de Parkland", Dc("r38_36")),
# A GUERRA DA NARRATIVA
("Abril de mil novecentos e sessenta e sete.", Dc("c1035_num")), ("Livros e artigos contra", JORNAL),
("O diretor da CIA, Richard Helms", Dc("helms", "c1035_num")), ("Número mil e trinta e cinco", Dc("c1035_num")),
("como responder às críticas", Dc("c1035_titulo")), ("O despacho explica a preocupação:", Dc("c1035_46")),
("as teorias da conspiração lançavam suspeita", Dc("c1035_falso")), ("O objetivo, escrito no papel", Dc("c1035_alvo")),
("A orientação era usar contatos", Dc("c1035_imprensa", "c1035_ativos")), ("Tem uma lenda na internet", Dc("r16_1035")),
("O relatório da Câmara diz que isso é exagero.", Dc("r16_1035")), ("A expressão já existia.", JORNAL[1:]),
("Mas o despacho mandou usar", Dc("c1035_alvo")), ("uma agência criada para espionar", Dc("c1035_ativos")),
("Esse documento só apareceu", Dc("r17_nyt")), ("E em dois mil e treze o historiador", Dc("r22_robarge")),
("E deu um nome para isso:", Dc("r23_benign")), ("acobertamento benigno.", Dc("r23_benign")), ("Benigno é a palavra da CIA.", Dc("r23_benign")),
# AS OUTRAS TEORIAS
("Sessenta anos de segredo", MULTIDAO), ("Vamos às mais famosas", JORNAL), ("A primeira é a do segundo atirador", Dc("dealey")),
("as testemunhas de Parkland, os policiais", Dc("r21_consp")), ("Mas a gravação que sustentava", Dc("r21_nas")),
("O homem do guarda-chuva:", Dc("desfile")), ("Em mil novecentos e setenta e oito, ele apareceu", CAPITOLIO2),
("Os três vagabundos:", POVO_DALLAS), ("A segunda grande teoria é a da máfia.", NOITE_DC), ("a CIA tinha contratado mafiosos", CASTRO),
("E Kennedy, ao mesmo tempo, deixava o irmão Robert", ROBERT), ("Jack Ruby, o homem que calou Oswald", Dc("ruby")),
("A terceira é a de Cuba.", CASTRO), ("Se a CIA tentava matar Castro", CASTRO[1:]), ("Quem levava isso a sério", LBJ),
("A Câmara concluiu que o governo cubano", MISSEIS), ("A quarta aponta para o próprio Johnson", LBJ + TV),
("E a quinta é a do filme de Oliver Stone:", MARINHA), ("Kennedy queria sair do Vietnã", NAVIOS),
("No dia seguinte ao enterro, Johnson", LBJ), ("Mas uma ordem de retirada", PENSATIVO),
("Em mil novecentos e noventa e sete, papéis da Comissão Warren", Dc("r16_semcons")),
("E é nesse espaço que mora a última", NOITE_DC),
# A ESTRELA AZUL
("A estrela azul.", Dc("di_0615")), ("Israel.", Dc("di_0615")), ("o deserto de Neguev", Dc("di_0615")),
("Kennedy queria impedir", DISCURSO), ("E em mil novecentos e sessenta e três ele aperta", Dc("di_0615")),
("Isso está nas cartas", Dc("di_0615")), ("Dois de abril de mil novecentos e sessenta e três.", CASA_BRANCA),
("Quinze de junho.", Dc("di_0615")), ("Kennedy escreve uma carta", Dc("di_0615")), ("Quatro de julho.", CASA_BRANCA[1:]),
("Kennedy manda uma carta quase igual", Dc("di_0615")), ("Eshkol responde em agosto", Dc("di_0819")),
("A primeira inspeção só acontece", Dc("di_0819")), ("Até aqui, tudo documentado.", Dc("di_0819")),
("A teoria nasce em mil novecentos e noventa e quatro", NOITE_DC), ("O livro foi denunciado", JANELA),
("James Angleton, o chefe da contraespionagem", Dc("r29_angleton")), ("Mas é aqui que a prova acaba.", Dc("capa")),
("O relatório da Câmara de dois mil e vinte e seis analisou", Dc("r06_paginas")), ("Eu procurei no texto inteiro", Dc("capa")),
("Nenhuma aparece.", Dc("r06_paginas")), ("Nenhum arquivo liberado até hoje", JANELA), ("Motivo não é prova.", PENSATIVO),
# POR QUE SÓ AGORA
("Se tudo isso estava nos arquivos", JANELA), ("os arquivos do comitê da Câmara estavam trancados", Dc("r21_2029")),
("O Congresso recebeu milhares", CAPITOLIO2), ("Em outubro de mil novecentos e noventa e dois", CAPITOLIO),
("Em janeiro de dois mil e vinte e cinco, uma ordem", Dc("r01_eo")), ("Saíram dois mil setecentos e nove", Dc("r06_paginas")),
("Foi tão rápido que o governo publicou", Dc("r10_cpf")), ("E foi desse material que saiu", Dc("capa")),
# O QUE DÁ PARA AFIRMAR
("Dezembro de mil novecentos e sessenta e três.", MEIO_MASTRO), ("Três semanas depois de Dallas.", NEVE),
("Robert Kennedy, irmão do presidente", ROBERT + Dc("r39_robert")), ("O recado diz que ele acredita", Dc("r39_rfk")),
("Em outubro de dois mil e vinte e cinco, o governo russo", Dc("r39_rfk")), ("O homem mais poderoso do governo", ROBERT),
("A CIA acompanhava Oswald desde", Dc("r31_lingual")), ("Três chefes da agência deram versões", Dc("r30_tres")),
("O homem que bancava os inimigos", Dc("jp_carteira")), ("A CIA escondeu da Comissão Warren que tentava", Dc("r17_paris")),
("E montou uma campanha", Dc("c1035_alvo")), ("O que não dá para afirmar:", PENSATIVO), ("que a CIA sabia antes", Dc("r34_semprova")),
("O relatório diz isso com todas as letras.", Dc("r34_semprova")), ("E que Israel teve qualquer papel.", Dc("di_0819")),
("A CIA não foi pega com a arma na mão.", JANELA), ("Foi pega mentindo", Dc("r31_nao")),
("E por sessenta anos o pedido do memorando", Dc("kz_public")), ("o público precisava se convencer.", Dc("kz_public")),
("Ainda tem arquivo fechado.", CHAMA), ("Quando abrir, a gente volta aqui.", MEIO_MASTRO),
]

POOL = {c: JANELA + CASA_BRANCA + NOITE_DC for c in T_}
POOL["DALLAS"] = CARREATA + POVO_DALLAS + TRISTEZA; POOL["O PÚBLICO PRECISA SE CONVENCER"] = CAVALOS + CAIXAO + AEREO + CHEFES
POOL["O HOMEM QUE A CIA NÃO CONHECIA"] = MOSCOU + JANELA + NOITE_DC; POOL["AS RESPOSTAS DOS CHEFES"] = CAPITOLIO2 + JANELA + CASTRO
POOL["HOWARD"] = CASTRO + NOITE_DC + JANELA; POOL["O PSIQUIATRA DE RUBY"] = NOITE_DC + LUTO + JANELA
POOL["A CABEÇA"] = POVO_DALLAS + TRISTEZA + AEREO; POOL["AS OUTRAS TEORIAS"] = MULTIDAO + JORNAL + NOITE_DC
POOL["A ESTRELA AZUL"] = DISCURSO + CASA_BRANCA + NOITE_DC; POOL["O QUE DÁ PARA AFIRMAR"] = CAIXAO + CHEFES + CHAMA + MEIO_MASTRO

KEY = [("Sexta-feira, vinte e dois de novembro", "22 DE NOVEMBRO DE 1963"), ("Lee Harvey Oswald, vinte e quatro anos", "LEE HARVEY OSWALD"),
       ("Um dono de boate chamado Jack Ruby", "JACK RUBY"), ("Nesse dia, o vice-procurador-geral", "NICHOLAS KATZENBACH"),
       ("Entre os sete membros estava Allen Dulles.", "ALLEN DULLES"), ("Era a lista de um programa chamado HTLINGUAL", "HTLINGUAL"),
       ("Uma oficial chamada Jane Roman", "JANE ROMAN"), ("Richard Helms, o chefe das operações", "RICHARD HELMS"),
       ("James Angleton, que chefiou", "JAMES ANGLETON"), ("Esse responsável era George Joannides", "GEORGE JOANNIDES"),
       ("Dan Hardway, que era investigador", "DAN HARDWAY"), ("O nome dele era Louis Jolyon West.", "LOUIS JOLYON WEST"),
       ("Outro arquivo, visto pelos investigadores", "EARLE CABELL · PREFEITO"), ("Em maio de dois mil e vinte e cinco, a força-tarefa", "DR. DONALD CURTIS"),
       ("Número mil e trinta e cinco", "DESPACHO 1035-960"), ("Chamava-se Louie Steven Witt.", "LOUIE STEVEN WITT"),
       ("o deserto de Neguev", "DIMONA · NEGUEV"), ("A teoria nasce em mil novecentos e noventa e quatro", "\"FINAL JUDGMENT\" (1994)"),
       ("Em janeiro de dois mil e vinte e cinco, uma ordem", "ORDEM EXECUTIVA 14176"), ("Saíram dois mil setecentos e nove", "2.709 DOCUMENTOS")]
CARDS = [("Howard Mark Gebler.", "HOWARD MARK GEBLER", "amarelo"), ("não.", "\"NÃO.\"", "vermelho"),
         ("acobertamento benigno.", "\"ACOBERTAMENTO BENIGNO\"", "vermelho"), ("Nenhuma aparece.", "ISRAEL · MOSSAD · DIMONA: ZERO", "branco"),
         ("Motivo não é prova.", "MOTIVO NÃO É PROVA.", "amarelo"), ("Foi pega mentindo sobre o homem que estava com ela.", "PEGA MENTINDO.", "vermelho")]
LISTA = []
