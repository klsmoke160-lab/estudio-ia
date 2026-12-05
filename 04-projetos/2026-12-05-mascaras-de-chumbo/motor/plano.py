"""Plano do vídeo sobre a "seita" do caso das máscaras de chumbo (Niterói, 1966).

Documentos: páginas do Correio da Manhã (1966 e 1967), cópias da Hemeroteca Digital da Biblioteca Nacional
publicadas no Internet Archive. Usadas como citação (Lei 9.610, art. 46, III), com jornal e data na tela.
Foto das vítimas: Wikimedia Commons, domínio público (governo brasileiro, c. 1966).
Filmagens de clima: Mixkit e Pexels (licença gratuita). Nenhuma imagem gerada por IA.
"""
import pathlib

B = pathlib.Path("/home/user/mk/mascaras"); PAG = B / "pag"; IMG = B / "img"; RAW2 = pathlib.Path("/home/user/mk/raw2")
def C(k, *ts): return [("clip", k, t) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]
def Fo(*ks): return [("foto", k) for k in ks]

# ---------- filmagens de clima ----------
CLIPS = {"mx30588": 15.0, "mx32953": 15.0, "mx17426": 22.88, "mx43370": 9.96, "mx4433": 43.76, "mx20464": 22.88,
         "px4684207": 37.2, "px9667286": 354.84}
CENAS = {k: [0.0, d] for k, d in CLIPS.items()}
RAW = {k: RAW2 / f"{k}.mp4" for k in CLIPS}
AR = {k: 16 / 9 for k in CLIPS}
PRE = {}
MATA = C("mx30588", 7); CEMITERIO = C("mx32953", 7); VELAS = C("mx17426", 6, 15); RADIO = C("mx43370", 5)
LUA = C("mx4433", 10, 30); NEVOA = C("mx20464", 8, 16); PAPEL = C("px4684207", 8, 22); FOSFORO = C("px9667286", 40, 120)

# ---------- páginas do jornal (caixas de marca-texto em pixels da página a 200 dpi) ----------
def fonte(d): return f"Correio da Manhã, {d} · Biblioteca Nacional / Internet Archive"
P24 = str(PAG / "1966-08-24_p5-05.jpg"); P30 = str(PAG / "1966-08-30_capa-01.jpg"); P31 = str(PAG / "1966-08-31_p11-11.jpg")
P01 = str(PAG / "1966-09-01_p11-11.jpg"); P03 = str(PAG / "1966-09-03_p8-08.jpg"); P04 = str(PAG / "1966-09-04_p12-12.jpg")
P10C = str(PAG / "1966-09-10_capa-01.jpg"); P10 = str(PAG / "1966-09-10_p8-08.jpg"); P11 = str(PAG / "1966-09-11_p11-11.jpg")
P16 = str(PAG / "1966-09-16_p9-09.jpg"); P27 = str(PAG / "1966-10-27_p11-11.jpg"); P67 = str(PAG / "1967-08-27_p14-14.jpg")
F24, F30, F31 = fonte("24 de agosto de 1966"), fonte("30 de agosto de 1966"), fonte("31 de agosto de 1966")
F01, F03, F04 = fonte("1.º de setembro de 1966"), fonte("3 de setembro de 1966"), fonte("4 de setembro de 1966")
F10, F11, F16 = fonte("10 de setembro de 1966"), fonte("11 de setembro de 1966"), fonte("16 de setembro de 1966")
F27, F67 = fonte("27 de outubro de 1966"), fonte("27 de agosto de 1967")
D = {
    # (arquivo, caixas de marca-texto, foco (x, y, largura visível), fonte)
    "e24_pag":      (P24, None, (0.15, 0.36, 0.40), F24),
    "e24_titulo":   (P24, [[113, 1336, 711, 1520]], None, F24),
    "e24_capsulas": (P24, [[333, 1834, 424, 1854], [199, 1911, 568, 1934]], None, F24),
    "e24_dinheiro": (P24, [[189, 1992, 388, 2012]], None, F24),
    "e30_capa":     (P30, None, (0.50, 0.45, 1.00), F30),
    "e30_marte":    (P30, [[359, 3068, 545, 3092], [251, 3185, 316, 3207]], None, F30),
    "e30_mascaras": (P30, [[191, 3020, 546, 3089]], None, F30),
    "e31_titulo":   (P31, [[2024, 185, 2627, 387]], None, F31),
    "e01_titulo":   (P01, [[1035, 2515, 1604, 2712]], None, F01),
    "e01_caio":     (P01, [[1471, 3055, 1627, 3075]], None, F01),
    "e03_titulo":   (P03, [[2024, 1738, 2600, 1918]], None, F03),
    "e03_tumultuar":(P03, [[2485, 2563, 2578, 2586]], None, F03),
    "e04_titulo":   (P04, [[1030, 1175, 1946, 1354]], None, F04),
    "e04_reacoes":  (P04, [[1143, 1642, 1312, 1667]], None, F04),
    "e10_capa":     (P10C, None, (0.50, 0.45, 1.00), F10),
    "e10_dificil":  (P10C, [[264, 2719, 396, 2744]], None, F10),
    "e10_luminoso": (P10, [[2077, 1466, 2458, 1499]], None, F10),
    "e10_recursos": (P10, [[2309, 1368, 2495, 1394]], None, F10),
    "e11_titulo":   (P11, [[1700, 195, 1930, 350]], None, F11),
    "e16_titulo":   (P16, [[1970, 170, 2525, 360]], None, F16),
    "e16_pensao":   (P16, [[2297, 564, 2362, 586]], None, F16),
    "e27_pag":      (P27, None, (0.22, 0.20, 0.45), F27),
    "e27_titulo":   (P27, [[116, 370, 713, 588]], None, F27),
    "e27_colab":    (P27, [[132, 1432, 409, 1481]], None, F27),
    "e27_drogas":   (P27, [[129, 1215, 409, 1287]], None, F27),
    "e27_ritual":   (P27, [[515, 975, 729, 998]], None, F27),
    "e27_causa":    (P27, [[536, 1373, 730, 1403]], None, F27),
    "e67_titulo":   (P67, [[1086, 1207, 1969, 1393]], None, F67),
    "e67_viagem":   (P67, [[1496, 1793, 1630, 1813]], None, F67),
    "e67_espiritismo": (P67, [[1414, 1839, 1594, 1859]], None, F67),
}

F_V = "Manoel Pereira da Cruz e Miguel José Viana (c. 1966) · Wikimedia Commons, domínio público"
FOTOS = {
    "dupla":  (str(IMG / "dupla.jpg"), 0.40, F_V),
    "miguel": (str(IMG / "miguel.jpg"), 0.40, F_V),
    "manoel": (str(IMG / "manoel.jpg"), 0.40, F_V),
}

TITULO = ("A SEITA DAS MÁSCARAS DE CHUMBO", "O que os jornais de 1966 contam", ("foto", "dupla"))

T_ = {"ABERTURA": "vermelho", "O MORRO DO VINTÉM": "ambar", "O DINHEIRO QUE SUMIU": "ambar", "O HOMEM QUE FALOU DE MARTE": "azul",
      "O GRUPO DE CAMPOS": "petroleo", "A POLÍCIA DESISTE": "ambar", "O RITUAL": "vermelho", "A ÚLTIMA VIAGEM": "petroleo",
      "O QUE SOBROU": "vermelho"}
NOMES_CAP = {k: k for k in T_}

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
ESTILO = dict(cinema=True, tint=T_, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.0,
              cama=-24, golpe=-3, lufs=-16.0,
              trilha=[(_M / "echoes-andrew-ev.mp3", "ABERTURA", -15),
                      (_M / "piano-horror-francisco-alvear.mp3", "O HOMEM QUE FALOU DE MARTE", -17),
                      (_M / "tapis-eugenio-mininni.mp3", "O RITUAL", -18),
                      (_M / "echoes-andrew-ev.mp3", "O QUE SOBROU", -15)])
AVISO = "PÁGINAS ORIGINAIS DO CORREIO DA MANHÃ (1966–1967) · FILMAGENS DE CLIMA ILUSTRATIVAS"

R = [
# ABERTURA — gancho: o bilhete, sobre a página que o cita; depois a contradição "seita" × jornais
("Dezesseis e trinta.", Dc("e24_capsulas")), ("Dezoito e trinta.", Dc("e24_capsulas")),
("Após efeito, proteger metais.", NEVOA), ("Aguardar sinal.", LUA), ("Máscara.", Dc("e30_mascaras")),
("Esse bilhete estava com dois homens", Fo("dupla")), ("Do lado deles, duas máscaras", MATA),
("Sessenta anos depois, quase todo vídeo", NEVOA), ("Eu fui atrás dos jornais da época", Dc("e24_pag", "e31_titulo")),
("E a palavra seita não aparece", Dc("e27_pag")),
("O que aparece é outra coisa.", PAPEL), ("Um grupo pequeno, numa cidade do", RADIO), ("Experiências feitas à noite.", LUA),
("Cápsulas inventadas por eles mesmos.", Dc("e27_drogas")), ("E um terceiro homem, que fazia", Dc("e30_marte")),
# O MORRO DO VINTÉM
("Em vinte de agosto de mil", MATA), ("Os dois eram de Campos", Fo("miguel", "manoel")), ("Técnicos em eletrônica.", RADIO),
("Casados, com a vida financeira", Fo("dupla")), ("A polícia achou que tinham morrido", Dc("e10_capa")),
("Não havia sinal de briga.", NEVOA), ("Não havia ferimento.", MATA), ("Ao lado deles, as máscaras", Dc("e30_mascaras")),
("E papéis com anotações.", PAPEL), ("O Correio da Manhã, de vinte", Dc("e24_titulo", "e24_capsulas")),
("Dentro da roupa de Miguel", Dc("e24_dinheiro")), ("Com eles, duas passagens", Dc("e24_dinheiro")), ("Nenhuma usada.", PAPEL),
# O DINHEIRO QUE SUMIU
("A primeira hipótese da polícia", Dc("e24_titulo")), ("As famílias contaram", Fo("dupla")), ("O jornal fala em quatro milhões", Dc("e24_pag")),
("Esse dinheiro nunca apareceu.", PAPEL), ("O delegado Idovan Ferreira e o", MATA + RADIO), ("Não acharam nada.", NEVOA),
("Mas um ladrão que deixa", Dc("e24_dinheiro")), ("E dez dias depois", LUA),
# O HOMEM QUE FALOU DE MARTE
("No dia trinta de agosto", Dc("e30_capa")), ("Élcio tinha sido preso em Campos.", Dc("e30_marte")),
("Era amigo de Manoel", Fo("manoel", "miguel")), ("E ele disse à polícia", Dc("e30_marte")),
("No dia seguinte, os policiais", Dc("e31_titulo") + MATA), ("A partir daí, a lista", Dc("e30_mascaras")),
("Cinco explicações.", LUA), ("Nenhuma provada.", NEVOA),
# O GRUPO DE CAMPOS
("É aqui que entra a tal seita.", VELAS), ("No primeiro de setembro, a manchete", Dc("e01_titulo")),
("Os policiais foram ouvir chefes", VELAS), ("Um general, professor de ioga", Dc("e01_caio")),
("Dois dias depois, a polícia", Dc("e03_titulo")), ("Segundo os delegados, essa história", Dc("e03_tumultuar")),
("Então, no dia dez de setembro", Dc("e10_luminoso")), ("Essa pessoa contou que", RADIO + LUA),
("E que nessa noite viu no céu", Dc("e10_luminoso") + LUA), ("Repare no que os documentos", PAPEL),
("Não um templo.", VELAS), ("Não um líder.", VELAS), ("Não fiéis.", VELAS), ("Mas um círculo de amigos", RADIO + Fo("dupla")),
("O que hoje chamam de seita", Dc("e27_pag")),
# A POLÍCIA DESISTE
("No mesmo dia dez de setembro", Dc("e10_dificil")), ("Nele, escreveu:", Dc("e10_dificil")), ("E:", Dc("e10_recursos")),
("Foi afastado.", Dc("e10_capa")), ("O inquérito passou", PAPEL), ("O legista Alberto Farah", Dc("e04_titulo")),
("Nenhuma deu resultado positivo.", Dc("e04_reacoes")), ("Ele mesmo admitiu", Dc("e04_titulo")),
("No dia onze de setembro", Dc("e11_titulo")), ("Em Campos, a Câmara", Dc("e16_titulo", "e16_pensao")),
# O RITUAL
("E então, em vinte e sete de outubro", Dc("e27_pag")), ("Saída da polícia:", Dc("e27_titulo")),
("É nessa matéria que o grupo", Dc("e27_titulo")), ("Élcio Correia Gomes, diz o jornal", Dc("e27_colab")),
("E segundo ele, Miguel e Manoel", Dc("e27_drogas")), ("Eles se retiravam para locais ermos.", MATA),
("E ali, depois de um ritual", Dc("e27_ritual")), ("Leia o bilhete de novo", Dc("e24_capsulas")),
("Não era um plano de fuga.", NEVOA), ("Não era um encontro com espiões.", LUA), ("Era o roteiro de um ritual.", VELAS),
("O delegado passou a acreditar", Dc("e27_pag")), ("E o laudo oficial terminou", Dc("e27_causa")),
# A ÚLTIMA VIAGEM
("Um ano depois, em agosto", Dc("e67_titulo") + CEMITERIO), ("Tanta gente foi ver", CEMITERIO),
("E foi ali que o irmão de Manoel", Fo("manoel")), ("Manoel se despediu dizendo", Dc("e67_viagem")),
("E que depois diria", Dc("e67_espiritismo")),
# O QUE SOBROU
("Os exames da exumação", CEMITERIO), ("Versões publicadas depois", PAPEL), ("Essas duas informações", PAPEL),
("Eu não as encontrei", Dc("e24_pag")), ("O que os documentos de mil", Dc("e27_titulo")),
("Dois técnicos de Campos subiram", MATA + Fo("dupla")), ("Eles faziam parte de um grupo", RADIO + LUA),
("Um integrante desse grupo", Dc("e30_marte")), ("Contou primeiro uma história", Dc("e03_tumultuar")), ("Depois contou a do ritual.", Dc("e27_ritual")),
("O dinheiro grande nunca apareceu.", Dc("e24_dinheiro")), ("A química nunca encontrou veneno.", Dc("e04_reacoes")),
("E a polícia escreveu", Dc("e27_titulo")), ("Se era uma seita", VELAS), ("Dois morreram no Morro do Vintém.", Fo("dupla")),
("E o terceiro foi a única pessoa", LUA + NEVOA),
]

POOL = {c: PAPEL + NEVOA for c in T_}
POOL["O MORRO DO VINTÉM"] = MATA + NEVOA; POOL["O GRUPO DE CAMPOS"] = VELAS + RADIO + LUA

KEY = [("Em vinte de agosto de mil", "20 DE AGOSTO DE 1966"), ("Os dois eram de Campos", "CAMPOS DOS GOYTACAZES (RJ)"),
       ("Dentro da roupa de Miguel", "Cr$ 157 MIL"), ("O jornal fala em quatro milhões", "Cr$ 4 MILHÕES"),
       ("No dia trinta de agosto", "ÉLCIO CORREIA GOMES"), ("Um general, professor de ioga", "GEN. CAIO MIRANDA"),
       ("Então, no dia dez de setembro", "GUARUS, CAMPOS"), ("No mesmo dia dez de setembro", "DELEGADO IDOVAN FERREIRA"),
       ("O legista Alberto Farah", "2.000 REAÇÕES"), ("E então, em vinte e sete de outubro", "27 DE OUTUBRO DE 1966"),
       ("Um ano depois, em agosto", "AGOSTO DE 1967")]
CARDS = [("eles pretendiam voltar.", "ELES IAM VOLTAR.", "branco"),
         ("Nenhuma provada.", "NENHUMA PROVADA.", "amarelo"),
         ("Era o roteiro de um ritual.", "O ROTEIRO DE UM RITUAL.", "vermelho")]
LISTA = []
