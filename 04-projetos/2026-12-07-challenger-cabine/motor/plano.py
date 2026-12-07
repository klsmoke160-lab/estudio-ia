"""Plano do vídeo longo do Challenger (narração DarkPlanner, 288 frases, 12 capítulos).

Documentos: relatório da Comissão Presidencial (Comissão Rogers, 1986), vol. 1, archive.org reporttopreside00unit,
páginas a 200 dpi em /home/user/mk/chal/pdf/pg com os trechos achados por motor/acha.py; páginas oficiais da NASA
(carta de J. P. Kerwin, transcrição da fita da cabine, apêndice F de Feynman), capturadas do nasa.gov com as caixas
dos trechos medidas no navegador. Fotos: NASA Image and Video Library. Filme: "STS-51L: Challenger Investigation",
fita de documentação da NASA para a Comissão Rogers (archive.org 51-L_challenger_investigation). Tudo obra do governo
dos EUA, domínio público. Nenhuma imagem gerada por IA, nenhuma imagem de restos humanos.
"""
import json, pathlib
from PIL import Image

B = pathlib.Path("/home/user/mk/chal"); PG = B / "pdf/pg"; WEB = B / "web/shot"; I = B / "img"; FILM = B / "film"
CROP = B / "webcrop"; CROP.mkdir(exist_ok=True)
def C(k, *ts): return [("clip", k, t) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]

# ---------- filme: fita de documentação da NASA para a Comissão Rogers (640×480, 29 min) ----------
RAW, CENAS, AR = {}, {}, {}
for k in ["inv"]:
    f = FILM / f"{k}.mp4"; RAW[k] = f; AR[k] = 4 / 3
    d = float((FILM / f"{k}.dur").read_text()); cs = [float(x) for x in (FILM / f"{k}.cuts").read_text().split()]
    CENAS[k] = [0.0] + [x for x in cs if 0 < x < d] + [d]
PRE = {}
v = lambda *ts: C("inv", *ts)
PLATAFORMA = v(3, 16); VAB = v(50); PECAS = v(75, 100); ESTEIRA = v(122, 137); PLAT_ORB = v(212, 242)
IGNICAO = v(227); DECOLA = v(332, 347, 677); BOLA = v(360, 375); TRILHAS = v(390, 405, 1172, 1187)
DIAGRAMA = v(437); FUMACA = v(452, 467, 482, 497, 602); JUNTA = v(617); CHAMA = v(692, 737, 752, 767, 782)
RUPTURA = v(857, 872, 887, 902, 917, 932, 947); NUVEM = v(962, 977, 992, 1007, 1022, 1037, 1052, 1082)
BOLA2 = v(1127, 1157); TRILHA_CIRC = v(1097); MAR = v(1262); FUNDO = v(1277, 1292, 1307); MAPA = v(1322)
HANGAR = v(1337); RECONST = v(1352, 1367, 1397, 1412, 1442, 1457, 1472, 1487)
DESTROCOS = v(1502, 1517, 1532, 1562, 1577, 1592, 1622, 1637, 1652, 1667); COMISSAO_CARD = v(1697, 1712)

# ---------- documentos ----------
RG = "Relatório da Comissão Presidencial sobre o acidente do Challenger, 1986, vol. 1"
def g(b):   # as caixas do pdftotext ficam meia linha acima do texto impresso: desce e alarga
    h = b[3] - b[1]; return [b[0], round(b[1] - 0.1 * h), b[2], round(b[3] + 0.55 * h)]
def r(p, caixas, foco=None): return (str(PG / f"p{p}.jpg"), [g(b) for b in caixas] if caixas else None, foco, f"{RG}, p. {p} do PDF")

KJ = json.load(open(WEB / "kerwin-caixas.json")); TJ = json.load(open(WEB / "trans-caixas.json")); FJ = json.load(open(WEB / "feyn-caixas.json"))
def web(nome, png, caixas, x0, x1, fonte, alto=1.25):
    """recorta da captura (página longa) uma 'folha' em volta do trecho, para a câmera não começar numa tira fina"""
    im = Image.open(WEB / png); wd = x1 - x0; hh = int(wd * alto)
    t = min(b[1] for b in caixas); bt = max(b[3] for b in caixas); y0 = max(0, min(int((t + bt) / 2 - hh * 0.45), im.height - hh))
    out = CROP / f"{nome}.jpg"
    if not out.exists(): im.crop((x0, y0, x1, y0 + hh)).convert("RGB").save(out, quality=92)
    return (str(out), [[b[0] - x0, b[1] - y0, b[2] - x0, b[3] - y0] for b in caixas], None, fonte)
FK = "NASA, carta de J. P. Kerwin a R. H. Truly, 28/07/1986 · nasa.gov"
FT = "NASA, transcrição da fita da cabine do STS-51L · nasa.gov"
FF = "R. P. Feynman, apêndice F do relatório da Comissão Rogers · nasa.gov"
def k(nome, *ch): return web("k_" + nome, "kerwin-full.png", [b for c in ch for b in KJ[c]], 600, 1840, FK)
def tr(nome, *ch):   # linhas da transcrição: marca a linha inteira (tempo, quem fala, fala)
    bx = [[706, b[1], b[2], b[3]] for c in ch for b in TJ[c]]; return web("t_" + nome, "trans-full.png", bx, 600, 1840, FT, alto=0.95)
def fe(nome, ch, x0=0, x1=1900): return web("f_" + nome, "feyn-full.png", FJ[ch], x0, x1, FF, alto=0.8)
def foto(arq, fy=0.45, larg=0.95, fonte="NASA (domínio público)"): return (str(I / arq), None, (0.5, fy, larg), fonte)

D = {
    # carta de Kerwin
    "k_manchete": k("manchete", "manchete"), "k_truly": k("truly", "truly"), "k_inconc": k("inconc", "inconclusive"),
    "k_c1": k("c1", "c1"), "k_c2": k("c2", "c2"), "k_c3": k("c3", "c3"), "k_g12": k("g12", "g12"), "k_q10": k("q10", "q10"),
    "k_sobrev": k("sobrev", "sobrev"), "k_65k": k("65k", "65k"), "k_245": k("245", "245"), "k_207": k("207", "207"),
    "k_200g": k("200g", "200g"), "k_semox": k("semox", "semox"), "k_ar": k("ar", "ar"), "k_manual": k("manual", "manual"),
    "k_tres": k("tres", "tres"), "k_cmd": k("cmd", "cmd"), "k_piloto": k("piloto", "piloto"), "k_outros": k("outros", "outros"),
    "k_agua": k("agua", "agua"), "k_48k": k("48k", "48k"), "k_minuto": k("minuto", "minuto"), "k_naovolta": k("naovolta", "naovolta"),
    "k_instinto": k("instinto", "instinto"), "k_vazamento": k("vazamento", "vazamento"), "k_cintos": k("cintos", "cintos"),
    "k_prova": k("prova", "prova"), "k_janelas": k("janelas", "janelas"), "k_detrito": k("detrito", "detrito"),
    "k_origem": k("origem", "origem"), "k_afip": k("afip", "afip"),
    # transcrição
    "t_titulo": web("t_titulo", "trans-full.png", TJ["titulo"], 600, 1840, FT, alto=0.6),
    "t_harness": tr("harness", "harness"), "t_scobee": tr("scobee", "scobee_nao"), "t_theregoes": tr("theregoes", "theregoes"),
    "t_roll": tr("roll", "roll"), "t_vento": tr("vento", "vento"), "t_throttle": tr("throttle", "throttle"),
    "t_uhoh": tr("uhoh", "uhoh"), "t_loss": tr("loss", "loss"),
    # Feynman
    "f_cem": fe("cem", "cem", 0, 1920), "f_roleta": fe("roleta", "roleta", 0, 1920), "f_natureza": fe("natureza", "natureza", 0, 1920),
    # relatório Rogers
    "r_capa": r(1, None, (0.5, 0.42, 0.9)), "r_36": r(31, [[661, 1007, 688, 1024], [86, 1040, 320, 1057]]),
    "r_15": r(31, [[566, 1107, 688, 1122], [86, 1138, 605, 1156]]), "r_puff": r(31, [[1061, 812, 1336, 829], [736, 841, 813, 861]]),
    "r_58": r(32, [[965, 310, 1361, 327], [767, 346, 986, 359]]), "r_causa": r(84, [[849, 215, 1395, 232], [799, 249, 996, 264]]),
    "r_flawed": r(94, [[327, 627, 740, 643], [290, 657, 436, 676]]), "r_unaware": r(94, [[400, 690, 739, 709], [290, 725, 373, 741]]),
    "r_mulloy": r(96, [[1085, 1467, 1356, 1487]]), "r_waivers": r(96, [[914, 1535, 1385, 1550]]),
    "r_appalled": r(102, [[714, 1339, 741, 1357], [206, 1368, 615, 1390]]),
    "r_hat": r(105, [[528, 182, 674, 199], [133, 216, 674, 233], [133, 251, 179, 266]]), "r_never": r(105, [[133, 312, 638, 332]]),
    "r_april": r(108, [[391, 840, 726, 862]]), "r_memo151": r(151, [[987, 1468, 1345, 1485], [803, 1501, 870, 1518]]),
    "r_roleta": r(160, [[1071, 557, 1290, 576]]),
    "memo": (str(PG / "p261.jpg"), [[296, 1058, 1010, 1084], [92, 1082, 338, 1108]], None, "Memorando de R. M. Boisjoly a R. K. Lund, 31/07/1985 · " + RG + ", p. 261 do PDF"),
    "memo_titulo": (str(PG / "p261.jpg"), [[346, 662, 935, 686]], None, "Memorando de R. M. Boisjoly a R. K. Lund, 31/07/1985 · " + RG),
    "memo_pag": (str(PG / "p261.jpg"), None, (0.5, 0.32, 0.95), "Memorando de R. M. Boisjoly a R. K. Lund, 31/07/1985 · " + RG),
    # fotos (NASA Image and Video Library)
    "tripulacao": foto("/home/user/estudio-ia/04-projetos/2026-12-07-challenger-cabine/img/tripulacao-S85-44253.jpg", 0.5, 0.95, "Tripulação do STS-51L, retrato oficial, NASA S85-44253"),
    "cafe": foto("51l-s-029.jpg", 0.5, 0.9, "Café da manhã antes do lançamento, 28/01/1986 · NASA 51L-S-029"),
    "crew_ksc": foto("S86-30460.jpg", 0.45, 0.9, "Tripulação no Centro Espacial Kennedy, 09/01/1986 · NASA S86-30460"),
    "gelo": foto("51L-10147.jpg", 0.4, 0.9, "Gelo na plataforma de lançamento, 28/01/1986 · NASA 51L-10147"),
    "comissao": foto("S86-28889.jpg", 0.45, 0.9, "Membros da Comissão Rogers no Centro Espacial Kennedy, 14/02/1986 · NASA S86-28889"),
    "pesca_srb": foto("51L-10162.jpg", 0.5, 0.9, "Recuperação da primeira peça do foguete esquerdo, março de 1986 · NASA 51L-10162"),
    "fumaca_foto": foto("51l-10096.jpg", 0.55, 0.9, "Fumaça preta na decolagem, 0,445 s · NASA 51L-10096"),
    "controle": foto("51L-S-002.jpg", 0.45, 0.9, "Controle da missão em Houston, 28/01/1986 · NASA 51L-S-002"),
    "memorial": foto("51l-s-127.jpg", 0.5, 0.95, "Cerimônia em memória da tripulação, Houston, 31/01/1986 · NASA 51L-S-127"),
    "decolagem": foto("51l-s-156.jpg", 0.5, 0.9, "Decolagem do Challenger, 28/01/1986 · NASA 51L-S-156"),
    "kerwin": foto("S71-52264.jpg", 0.3, 0.95, "Joseph P. Kerwin · NASA S71-52264"),
    "truly": foto("S79-36527.jpg", 0.3, 0.95, "Richard H. Truly · NASA S79-36527"),
    "mcauliffe": foto("S85-41239.jpg", 0.3, 0.95, "Christa McAuliffe, retrato oficial · NASA S85-41239"),
    "mcnair": foto("S85-36539.jpg", 0.3, 0.95, "Ronald McNair, retrato oficial · NASA S85-36539"),
    "scobee": foto("S85-40173.jpg", 0.4, 0.9, "Dick Scobee em treinamento, 1985 · NASA S85-40173"),
    "smith": foto("S85-40174.jpg", 0.3, 0.95, "Michael Smith em treinamento, 1985 · NASA S85-40174"),
    "fuga": foto("S86-25183.jpg", 0.35, 0.95, "Treino de fuga de emergência, 1986 · NASA S86-25183"),
    "espelho": foto("KSC-2015-1214.jpg", 0.5, 0.9, "Memorial dos astronautas, Centro Espacial Kennedy, 28/01/2015 · NASA KSC-2015-1214"),
}
FOTOS = {}

TITULO = ("O QUE A NASA ESCREVEU", "sobre a cabine do Challenger", ("doc", "k_245"))

T_ = {"ABERTURA": "vermelho", "VINTE E OITO DE JANEIRO": "azul", "O QUE A TV NÃO MOSTROU": "vermelho", "A BUSCA": "petroleo",
      "A CARTA DE KERWIN": "ambar", "OS TRÊS PACOTES DE AR": "vermelho", "A TRANSCRIÇÃO FALSA": "petroleo",
      "O AVISO DE MIL NOVECENTOS E OITENTA E CINCO": "ambar", "A NOITE ANTERIOR": "azul", "A COMISSÃO": "petroleo",
      "O QUE FICOU NO FUNDO": "verde", "O QUE DÁ PARA AFIRMAR": "vermelho"}
NOMES_CAP = {k_: k_ for k_ in T_}; NOMES_CAP["O AVISO DE MIL NOVECENTOS E OITENTA E CINCO"] = "O AVISO DE 1985"

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
ESTILO = dict(cinema=True, tint=T_, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.0,
              cama=-24, golpe=-3, lufs=-16.0,
              grade_filme=["eq=saturation=0.72:contrast=1.12:brightness=-0.035:gamma=0.94", "colorbalance=rs=0.03:bs=-0.05:rm=0.03:bm=-0.05"],
              trilha=[(_M / "echoes-andrew-ev.mp3", "ABERTURA", -15),
                      (_M / "piano-horror-francisco-alvear.mp3", "A BUSCA", -17),
                      (_M / "tapis-eugenio-mininni.mp3", "OS TRÊS PACOTES DE AR", -18),
                      (_M / "echoes-andrew-ev.mp3", "O AVISO DE MIL NOVECENTOS E OITENTA E CINCO", -16),
                      (_M / "piano-horror-francisco-alvear.mp3", "A COMISSÃO", -17),
                      (_M / "echoes-andrew-ev.mp3", "O QUE DÁ PARA AFIRMAR", -15)])
AVISO = "DOCUMENTOS ORIGINAIS · FILME E FOTOS DA NASA, DOMÍNIO PÚBLICO"

R = [
# ABERTURA
("Dois minutos e quarenta e cinco segundos.", Dc("k_245")), ("Foi esse o tempo que a cabine", NUVEM[:1] + Dc("k_245")),
("Quem escreveu esse número", Dc("k_manchete")), ("Na mesma carta, um médico", Dc("kerwin")),
("No fundo do mar, os mergulhadores", FUNDO[:1] + Dc("k_tres")), ("Três tinham sido acionados.", Dc("k_tres")),
("Esses pacotes não abrem sozinhos.", Dc("k_manual")), ("Alguém precisa ligar cada um", Dc("k_manual")),
("Na televisão, o que o mundo viu", BOLA[:1] + TRILHAS[:1]), ("Os documentos contam uma história", Dc("k_c1")),
("Nesse vídeo eu vou mostrar o que a NASA", Dc("tripulacao")), ("a fita com as últimas falas", Dc("t_uhoh", "memo")),
("E vou mostrar também o ponto exato", Dc("k_c1")),
# VINTE E OITO DE JANEIRO
("Terça-feira, vinte e oito de janeiro", PLATAFORMA[:1]), ("Cabo Canaveral, na Flórida.", PLATAFORMA[1:]),
("Naquela manhã, a temperatura", Dc("gelo", "r_36")), ("O relatório oficial da investigação registraria", Dc("r_15")),
("A bordo estavam sete pessoas.", Dc("tripulacao")), ("O comandante, Dick Scobee.", Dc("scobee")), ("O piloto, Michael Smith.", Dc("smith")),
("Os especialistas de missão", Dc("mcnair")), ("O engenheiro Gregory Jarvis.", Dc("crew_ksc")), ("E Christa McAuliffe", Dc("mcauliffe")),
("Por causa dela, milhares de alunos", Dc("cafe")), ("Dentro da cabine havia um gravador.", Dc("t_titulo")),
("Ele registrava o que a tripulação", Dc("t_titulo")), ("Ela começa dois minutos e cinco", Dc("t_harness")),
("Os quatro que falam estavam", Dc("crew_ksc")), ("Scobee, Smith, Onizuka e Resnik.", Dc("tripulacao")),
("McNair, Jarvis e McAuliffe estavam", Dc("cafe")), ("Um minuto e trinta e três segundos antes", Dc("t_harness")),
("\"Os cintos de vocês estão travados?\"", Dc("t_harness")), ("Cinco segundos depois, o comandante", Dc("t_scobee")),
("\"Eu não vou travar o meu.", Dc("t_scobee")), ("Posso precisar alcançar", Dc("t_scobee")), ("Guarde essa frase.", Dc("scobee")),
("Ela vai voltar.", PLAT_ORB[:1]), ("O resto da contagem é rotina.", PLAT_ORB[1:]), ("Checagens, números, pequenas piadas.", Dc("controle")),
("Seis segundos antes do lançamento", IGNICAO), ("\"Lá vão eles, pessoal.\"", Dc("t_theregoes") + IGNICAO),
("Às onze e trinta e oito da manhã", Dc("decolagem") + DECOLA[:1]), ("Sete segundos depois, Scobee", Dc("t_roll")),
("Aos dezenove segundos", DECOLA[1:2]), ("\"Parece que tem bastante vento", Dc("t_vento")),
("Aos um minuto e dez segundos", DECOLA[2:] + Dc("controle")), ("Scobee confirma:", Dc("t_throttle")),
("\"Entendido, acelerando ao máximo.\"", Dc("t_throttle")), ("Três segundos depois, aos um minuto e treze", CHAMA[:1]),
("\"Uh-oh.\"", Dc("t_uhoh")), ("Na transcrição oficial, a linha seguinte", Dc("t_loss")),
("É um aviso técnico, em letras maiúsculas", Dc("t_loss")), ("perda de todos os dados.", Dc("t_loss")),
# O QUE A TV NÃO MOSTROU
("Para entender o que aconteceu dentro da cabine", BOLA[1:]), ("O ônibus espacial subia preso", PLAT_ORB[:1] + DIAGRAMA),
("Esses foguetes eram feitos em partes", PECAS[:1]), ("Entre uma parte e outra havia uma junta", JUNTA),
("Em inglês, esses anéis", JUNTA), ("As câmeras de acompanhamento filmaram", FUMACA[:1]),
("E a investigação analisou esses filmes", FUMACA[1:2]), ("Aos zero vírgula seis sete oito", Dc("r_puff") + FUMACA[2:3]),
("Até os dois segundos e meio", FUMACA[3:5]), ("Depois, a fumaça para.", Dc("fumaca_foto")),
("Por quase um minuto, nada", DECOLA[2:]), ("Aos cinquenta e oito vírgula", Dc("r_58") + CHAMA[1:2]),
("Em meio segundo, a chama", CHAMA[2:4]), ("Esse jato de fogo atinge", CHAMA[4:] + RUPTURA[:1]),
("Aos setenta e três segundos, a estrutura", RUPTURA[1:3]), ("O que a televisão mostrou como uma explosão", RUPTURA[3:4]),
("a nave se partindo em pedaços", RUPTURA[4:6] + NUVEM[:1]), ("Os dois foguetes auxiliares saíram", TRILHAS[:2]),
("Aos cento e dez segundos", TRILHA_CIRC), ("E a cabine da tripulação, uma das partes", NUVEM[1:3]),
("É aqui que entra a carta da NASA.", Dc("k_truly")), ("Segundo ela, no momento da ruptura", Dc("k_g12")),
("Em menos de dez segundos", Dc("k_q10")), ("A carta diz que a análise médica", Dc("k_sobrev")),
("Mas a cabine não começou a cair", NUVEM[3:4]), ("Ela ainda vinha embalada", NUVEM[4:5]), ("Continuou subindo, sem motor", Dc("k_65k")),
("Ficou acima dos catorze quilômetros", Dc("k_minuto")), ("Depois, desceu.", TRILHAS[2:3]),
("Bateu no oceano Atlântico", Dc("k_245", "k_207")), ("No impacto com a água, a desaceleração", Dc("k_200g")),
("A carta descreve essa força", Dc("k_200g")),
# A BUSCA
("Nas semanas seguintes, a Marinha", MAR + MAPA), ("O objetivo era duplo.", MAR), ("Achar as peças do foguete direito", Dc("pesca_srb")),
("E achar a cabine.", FUNDO[1:2]), ("No dia sete de março", FUNDO[2:] + FUNDO[:1]), ("A confirmação veio no dia seguinte.", MAR),
("Nos dias que vieram depois, a NASA", HANGAR), ("Esse trabalho foi feito com discrição.", RECONST[:1]),
("A NASA só divulgou o que os destroços", Dc("k_manchete")), ("Uma das peças recuperadas foi o gravador", RECONST[1:2]),
("Mesmo depois de semanas na água", FUNDO[:1]), ("É dessa fita que vem a transcrição", Dc("t_titulo")),
("E ela termina com aquele aviso", Dc("t_uhoh")), ("O gravador era alimentado", RECONST[2:3]), ("Quando a nave se desfez, ele parou.", RUPTURA[6:]),
("tudo o que aconteceu dentro da cabine depois", Dc("t_loss")), ("O que se sabe sobre esses dois minutos", RECONST[3:5]),
("Dos próprios destroços.", DESTROCOS[:1]),
# A CARTA DE KERWIN
("No dia vinte e oito de julho", Dc("k_manchete")), ("A primeira foi a transcrição da fita.", Dc("t_titulo")),
("A segunda foi uma carta.", Dc("k_truly")), ("Ela foi escrita pelo doutor Joseph Kerwin", Dc("kerwin")),
("Na época, ele era especialista", Dc("kerwin")), ("A carta era endereçada ao contra-almirante", Dc("truly", "k_truly")),
("E o assunto era o mais delicado", Dc("memorial")), ("como os astronautas do Challenger morreram.", Dc("tripulacao")),
("Kerwin começa com uma admissão.", Dc("k_inconc")), ("Os resultados, ele escreve", Dc("k_inconc")),
("Depois, ele resume tudo em três", Dc("k_c1")), ("A primeira:", Dc("k_c1")), ("a causa da morte dos astronautas do Challenger não pode ser determinada com certeza.", Dc("k_c1")),
("A segunda:", Dc("k_c2")), ("as forças a que a tripulação foi exposta", Dc("k_c2")), ("A terceira:", Dc("k_c3")),
("a tripulação possivelmente, mas não com certeza", Dc("k_c3")), ("Repare nas palavras.", Dc("k_c3")),
("É uma carta escrita com muito cuidado", Dc("k_c1")), ("A própria equipe do Instituto de Patologia", Dc("k_afip")),
("Então a pergunta que fica é:", NUVEM[5:6]), ("a cabine perdeu pressão ou não?", NUVEM[6:7]),
("Se perdeu, a mais de catorze", Dc("k_48k")), ("Se não perdeu, a tripulação", TRILHAS[3:]),
("A carta tenta responder olhando para as janelas.", Dc("k_janelas")), ("Mas o dano causado pelo impacto", Dc("k_janelas")),
("Kerwin registra um único detalhe", Dc("k_detrito")), ("Havia um pedaço de destroço cravado", Dc("k_detrito")),
("De onde ele veio", Dc("k_origem")), ("Sobre a pressão da cabine, a investigação", DESTROCOS[1:2]),
("Mas havia outra pista.", DESTROCOS[2:3]), ("E essa estava nos assentos.", Dc("crew_ksc")),
# OS TRÊS PACOTES DE AR
("Cada astronauta tinha, junto ao assento", Dc("crew_ksc")), ("A NASA chamava isso de PEAP", Dc("k_ar")),
("Ele foi feito para uma situação", Dc("fuga")), ("uma fuga em terra", Dc("fuga")), ("Fornecia ar comum", Dc("k_ar")),
("E ele não ligava sozinho.", Dc("k_manual")), ("Precisava ser acionado com a mão.", Dc("k_manual")),
("A carta de Kerwin diz o seguinte:", Dc("k_tres")), ("quatro desses pacotes foram recuperados", Dc("k_tres")),
("O do comandante Scobee não tinha", Dc("k_cmd", "scobee")), ("Um dos que foram acionados era o do piloto", Dc("k_piloto", "smith")),
("Os outros dois não puderam", Dc("k_outros")), ("E aqui vem a frase mais importante", Dc("k_agua")),
("Segundo Kerwin, as evidências indicam", Dc("k_agua")), ("alguém, dentro da cabine, ligou", NUVEM[7:]),
("Isso quer dizer que pelo menos parte", Dc("tripulacao")), ("Quanto tempo depois eles perderam", Dc("k_c3")),
("Mas ela explica o raciocínio.", Dc("k_48k")), ("Quando a cabine se soltou", Dc("k_semox")), ("Só sobraram alguns segundos", Dc("k_semox")),
("Se a cabine perdeu pressão naquela altitude", Dc("k_naovolta")), ("E acionar os pacotes de ar, segundo a carta", Dc("k_instinto")),
("Só que esses pacotes tinham ar comum", Dc("k_ar")), ("A carta diz que, se a cabine tivesse um vazamento", Dc("k_vazamento")),
("Existe ainda um outro relato", Dc("smith")), ("Não é.", Dc("k_truly")), ("O astronauta Mike Mullane", PLAT_ORB[1:]),
("Segundo Mullane, esses interruptores", Dc("controle")), ("Para mudar a posição", Dc("controle")),
("Não é algo que acontece por acaso.", Dc("smith")), ("Mullane também escreveu que a válvula", Dc("crew_ksc")),
("Quem estava sentado atrás", Dc("tripulacao")), ("Esse relato é do Mullane.", Dc("k_truly")),
("A carta de Kerwin não fala dos interruptores.", Dc("k_truly")), ("E há um último detalhe nos assentos.", Dc("crew_ksc")),
("Kerwin escreve que, no impacto com a água", Dc("k_cintos")), ("Você lembra da fita.", Dc("t_harness")),
("Um minuto e meio antes do lançamento, o comandante", Dc("t_scobee")), ("Os documentos não dizem quando isso mudou.", Dc("k_cintos")),
("A carta diz só que os cintos travados", Dc("k_cintos")), ("E completa, na mesma frase:", Dc("k_prova")),
("mas isso não é uma prova.", Dc("k_prova")),
# A TRANSCRIÇÃO FALSA
("O silêncio da fita depois", Dc("t_loss")), ("Em mil novecentos e noventa e um", TRILHAS[1:2]),
("Nessa versão, a gravação continuava", NUVEM[:1]), ("A tripulação gritava", TRILHAS[2:3]),
("O texto dizia que a fita vinha", Dc("mcauliffe")), ("Esse texto circulou por décadas.", TRILHAS[3:]), ("Ainda circula.", BOLA2[:1]),
("É falso.", Dc("t_loss")), ("O gravador real da cabine dependia", Dc("t_loss")), ("A NASA nunca divulgou nenhuma gravação", Dc("t_titulo")),
("O Weekly World News era", BOLA2[1:]), ("Mas a transcrição falsa pegou", Dc("k_c1")),
("O que a tripulação viveu naqueles", Dc("tripulacao")), ("Para entender por que a tripulação estava ali", Dc("gelo")),
# O AVISO DE 1985
("Os foguetes auxiliares do ônibus espacial eram fabricados", PECAS[1:] + VAB), ("Os anéis de borracha das juntas", JUNTA),
("Em voos anteriores, peças recuperadas", RECONST[5:6]), ("Um dos engenheiros da Thiokol", Dc("memo_pag")),
("No dia trinta e um de julho", Dc("memo_pag")), ("O título era:", Dc("memo_titulo")), ("erosão dos anéis", Dc("memo_titulo")),
("No texto, ele explicava", Dc("memo_pag")), ("E escreveu uma frase que a comissão", Dc("r_memo151")),
("\"O resultado seria uma catástrofe", Dc("memo")), ("perda de vidas humanas.\"", Dc("memo")),
("O problema era conhecido também dentro da NASA.", ESTEIRA[:1]), ("A agência chegou a classificar", Dc("r_waivers")),
("Mas o relatório oficial mostra que essa restrição", Dc("r_mulloy", "r_waivers")), ("Os voos iam e voltavam.", DECOLA[:1]),
("E cada volta bem-sucedida", Dc("r_roleta")),
# A NOITE ANTERIOR
("Na noite de vinte e sete de janeiro", PLATAFORMA[:1] + Dc("gelo")), ("Os engenheiros da Thiokol ficaram alarmados.", Dc("r_36")),
("A borracha dos anéis endurece no frio", JUNTA), ("Foi marcada uma teleconferência", Dc("controle")),
("Bob Lund, o mesmo que tinha recebido", Dc("memo_pag")), ("não lançar com temperatura abaixo", Dc("r_unaware")),
("Era a temperatura mais baixa", Dc("r_15")), ("A previsão para a manhã seguinte", Dc("gelo")),
("A reação da NASA está registrada", Dc("r_capa")), ("Segundo Boisjoly, George Hardy", Dc("r_appalled")),
("Lawrence Mulloy admitiu ter dito", Dc("r_april")), ("\"Meu Deus, Thiokol", Dc("r_april")), ("Em abril que vem?\"", Dc("r_april")),
("Depois, ele disse que a frase", Dc("r_april")), ("Joe Kilminster, um dos vice-presidentes", Dc("r_hat")),
("Então a Thiokol pediu uma pausa", Dc("r_hat")), ("A conversa durou cerca de trinta minutos.", Dc("r_hat")),
("Nessa conversa, segundo o depoimento", Dc("r_hat")), ("Quando a teleconferência voltou", Dc("r_never")),
("Recomendou o lançamento.", Dc("r_never")), ("Por escrito.", Dc("r_never")), ("Boisjoly contou à comissão", Dc("r_never")),
("Nenhum.", Dc("r_never")), ("E o relatório oficial registra uma coisa", Dc("r_flawed")),
("Os gerentes que deram a palavra final", Dc("r_unaware")), ("Na manhã seguinte, havia gelo", Dc("gelo")),
("O Challenger subiu às onze e trinta e oito.", Dc("decolagem")),
# A COMISSÃO
("Poucos dias depois do acidente, o presidente", Dc("r_capa")), ("Ela foi chefiada por William Rogers", Dc("comissao")),
("Entre os membros estavam Neil Armstrong", Dc("comissao")), ("Numa audiência pública em fevereiro", JUNTA),
("Pegou um pedaço da borracha", JUNTA), ("Quando soltou, a borracha", Dc("r_36")), ("No frio, ela perdia", Dc("gelo")),
("Era isso que os engenheiros da Thiokol tinham tentado", Dc("r_never")), ("O relatório final foi entregue", Dc("r_capa")),
("A conclusão sobre a causa foi direta:", Dc("r_causa")), ("a vedação da junta de trás", Dc("r_causa") + COMISSAO_CARD[1:]),
("E o capítulo cinco começa", Dc("r_flawed")), ("\"A decisão de lançar o Challenger foi falha.\"", Dc("r_flawed")),
("Feynman ainda escreveu um texto próprio", Dc("f_cem")), ("Nele, ele conta que perguntou", Dc("f_cem")),
("Os engenheiros estimavam algo", Dc("f_cem")), ("A gerência falava em uma em cem mil.", Dc("f_cem")),
("Feynman comparou a lógica da agência", Dc("f_roleta")), ("o fato de o primeiro tiro", Dc("f_roleta")),
("E terminou o apêndice com a frase", Dc("f_natureza")), ("\"Para uma tecnologia ter sucesso", Dc("f_natureza")),
# O QUE FICOU NO FUNDO
("Depois da investigação, sobrou a pergunta", HANGAR), ("o que fazer com os destroços?", DESTROCOS[3:4]),
("A resposta veio em janeiro", DESTROCOS[4:5]), ("As peças recuperadas do Challenger foram colocadas", DESTROCOS[5:7]),
("Por quase trinta anos", DESTROCOS[7:8]), ("Em dois mil e quinze, a NASA retirou", Dc("espelho")),
("Mas nem tudo tinha sido recuperado.", FUNDO[:1]), ("Em dois mil e vinte e dois, mergulhadores", MAR + FUNDO[1:2]),
("No dia dez de novembro", FUNDO[2:]), ("era um pedaço do Challenger", DESTROCOS[8:9]),
("Trinta e seis anos depois", MAR),
# O QUE DÁ PARA AFIRMAR
("Então, o que os documentos provam?", Dc("r_capa")), ("Provam que a nave se partiu", Dc("r_causa") + RUPTURA[2:3]),
("Provam que um engenheiro avisou", Dc("memo")), ("Provam que na noite anterior", Dc("r_hat", "r_never")),
("Provam que a cabine continuou subindo", Dc("k_65k", "k_245")), ("E provam que três pacotes", Dc("k_tres", "k_agua")),
("O que os documentos não provam é o resto.", NUVEM[2:3]), ("Não provam quanto tempo", Dc("k_c3")),
("Não provam se a cabine perdeu pressão.", Dc("k_janelas")), ("Não provam quem acionou cada pacote.", Dc("k_outros")),
("A conversa gravada termina numa palavra só.", Dc("t_uhoh")), ("A carta da NASA diz isso com todas as letras:", Dc("k_c1")),
("a causa da morte dos astronautas do Challenger não pode ser determinada com certeza.", Dc("k_c1")),
("O que a carta deixa claro é que a história", BOLA[:1]), ("Ela continuou por mais dois minutos", Dc("k_245") + TRILHAS[1:2]),
("E começou bem antes, num memorando", Dc("memo", "tripulacao")),
]

POOL = {c: NUVEM + TRILHAS for c in T_}
POOL["VINTE E OITO DE JANEIRO"] = PLATAFORMA + PLAT_ORB + ESTEIRA; POOL["A BUSCA"] = MAR + FUNDO + RECONST
POOL["A CARTA DE KERWIN"] = NUVEM + RECONST; POOL["OS TRÊS PACOTES DE AR"] = NUVEM + TRILHAS
POOL["O AVISO DE MIL NOVECENTOS E OITENTA E CINCO"] = PECAS + JUNTA + FUMACA; POOL["A NOITE ANTERIOR"] = PLATAFORMA + PLAT_ORB
POOL["A COMISSÃO"] = RECONST + DESTROCOS; POOL["O QUE FICOU NO FUNDO"] = DESTROCOS + MAR + FUNDO

KEY = [("Terça-feira, vinte e oito de janeiro", "28 DE JANEIRO DE 1986"), ("Naquela manhã, a temperatura", "36 °F · 2 °C"),
       ("O comandante, Dick Scobee.", "DICK SCOBEE · COMANDANTE"), ("O piloto, Michael Smith.", "MICHAEL SMITH · PILOTO"),
       ("E Christa McAuliffe", "CHRISTA McAULIFFE"), ("Às onze e trinta e oito da manhã", "11h38"),
       ("Aos zero vírgula seis sete oito", "0,678 s"), ("Aos cinquenta e oito vírgula", "58,788 s"),
       ("Aos setenta e três segundos, a estrutura", "73 s"), ("Continuou subindo, sem motor", "19.800 m"),
       ("Bateu no oceano Atlântico", "2 MIN 45 S · 333 KM/H"), ("No dia sete de março", "7 DE MARÇO DE 1986 · USS PRESERVER"),
       ("Ela foi escrita pelo doutor Joseph Kerwin", "DR. JOSEPH P. KERWIN"), ("A carta era endereçada ao contra-almirante", "RICHARD H. TRULY"),
       ("A NASA chamava isso de PEAP", "PEAP · PACOTE DE AR DE EMERGÊNCIA"), ("O astronauta Mike Mullane", "MIKE MULLANE · \"RIDING ROCKETS\" (2006)"),
       ("Em mil novecentos e noventa e um", "WEEKLY WORLD NEWS · 1991"), ("Um dos engenheiros da Thiokol", "ROGER BOISJOLY"),
       ("No dia trinta e um de julho", "31 DE JULHO DE 1985"), ("Segundo Boisjoly, George Hardy", "GEORGE HARDY · NASA"),
       ("Lawrence Mulloy admitiu", "LAWRENCE MULLOY · NASA"), ("Joe Kilminster", "JOE KILMINSTER · THIOKOL"),
       ("Nessa conversa, segundo o depoimento", "JERRY MASON · THIOKOL"), ("Ela foi chefiada por William Rogers", "COMISSÃO ROGERS"),
       ("Feynman ainda escreveu um texto próprio", "RICHARD FEYNMAN · APÊNDICE F"), ("No dia dez de novembro", "10 DE NOVEMBRO DE 2022")]
CARDS = [("\"Uh-oh.\"", "\"UH-OH.\"", "branco"), ("perda de todos os dados.", "LOSS OF ALL DATA", "vermelho"),
         ("Três tinham sido acionados.", "3 DE 4", "amarelo"), ("Não com certeza.", "\"NOT CERTAINLY\"", "amarelo"),
         ("É falso.", "FALSO.", "vermelho"), ("Nenhum.", "NENHUM.", "vermelho"),
         ("mas isso não é uma prova.", "\"DOES NOT CONSTITUTE PROOF\"", "amarelo")]
LISTA = []
