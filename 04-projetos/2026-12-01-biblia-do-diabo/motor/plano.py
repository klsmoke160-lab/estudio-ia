"""Plano do vídeo sobre o Codex Gigas, a "Bíblia do Diabo".

Páginas do códice: digitalização da Biblioteca Nacional da Suécia (HS A 148, foto Per B. Adolphson),
publicada na World Digital Library / Biblioteca do Congresso dos EUA. Uso livre com esse crédito.
Pinturas e gravuras: domínio público (Metropolitan, Nationalmuseum de Estocolmo via Europeana, Wikimedia,
Koninklijke Bibliotheek via Europeana). Filmagens de clima: Mixkit e Pexels (licença gratuita).
Nenhuma imagem gerada por IA.
"""
import pathlib

B = pathlib.Path("/home/user/mk/codex"); PAG = B / "pag"; IMG = B / "img"; RAW2 = pathlib.Path("/home/user/mk/raw2")
def C(k, *ts): return [("clip", k, t) for t in ts]
def Dc(*ks): return [("doc", k) for k in ks]
def Fo(*ks): return [("foto", k) for k in ks]

# ---------- filmagens de clima ----------
CLIPS = {"px9667286": 354.84, "px10802584": 29.5, "mx36234": 22.1, "mx203": 42.9, "px4684207": 37.2, "mx48574": 15.0, "mx20464": 22.9}
CENAS = {k: [0.0, d] for k, d in CLIPS.items()}
RAW = {k: RAW2 / f"{k}.mp4" for k in CLIPS}
AR = {k: 16 / 9 for k in CLIPS}
PRE = {}
FOSFORO = C("px9667286", 40, 120); LAREIRA = C("px10802584", 8, 18); PAPELFOGO = C("mx36234", 6, 14)
TINTA = C("mx203", 12, 28); PAPEL = C("px4684207", 8, 22); ESTANTE = C("mx48574", 3, 9); NEVOA = C("mx20464", 8)

# ---------- páginas do códice (documento: o motor aproxima até o foco) ----------
F_CG = "Codex Gigas (HS A 148) · Biblioteca Nacional da Suécia · foto Per B. Adolphson"
P = lambda n: str(PAG / n.replace(".jpg", "_c.jpg"))   # cópias clareadas (gama 0,85)
D = {
    # (arquivo, caixas de marca-texto, foco (x, y, largura visível), fonte)
    "capa":          (P("p0001.jpg"), None, (0.50, 0.50, 1.00), F_CG),
    "lombada":       (P("p0627.jpg"), None, (0.50, 0.50, 0.95), F_CG),
    "lado":          (P("p0629.jpg"), None, (0.50, 0.55, 0.95), F_CG),
    "pag1":          (P("p0002.jpg"), None, (0.50, 0.50, 1.00), F_CG),
    "pag1_alfabeto": (P("p0002.jpg"), None, (0.42, 0.20, 0.45), F_CG),
    "texto":         (P("p0004_hi.jpg"), None, (0.50, 0.50, 1.00), F_CG),
    "letras":        (P("p0004_hi.jpg"), None, (0.50, 0.30, 0.13), F_CG),
    "letras2":       (P("p0004_hi.jpg"), None, (0.70, 0.38, 0.20), F_CG),
    "biblia":        (P("p0585.jpg"), None, (0.45, 0.50, 1.00), F_CG),
    "biblia_ini":    (P("p0585.jpg"), None, (0.30, 0.72, 0.35), F_CG),
    "calendario":    (P("p0608.jpg"), None, (0.50, 0.50, 1.00), F_CG),
    "novembro":      (P("p0618.jpg"), None, (0.50, 0.50, 1.00), F_CG),
    "novembro_alto": (P("p0618.jpg"), None, (0.35, 0.18, 0.45), F_CG),
    "confissao":     (P("p0570.jpg"), None, (0.50, 0.50, 1.00), F_CG),
    "confissao2":    (P("p0571.jpg"), None, (0.50, 0.45, 0.60), F_CG),
    "feitico":       (P("p0578.jpg"), None, (0.50, 0.50, 1.00), F_CG),
    "feitico_det":   (P("p0578.jpg"), None, (0.40, 0.30, 0.30), F_CG),
    "jerusalem":     (P("p0576.jpg"), None, (0.55, 0.48, 0.80), F_CG),
    "jerusalem_det": (P("p0576.jpg"), None, (0.55, 0.40, 0.35), F_CG),
    "diabo":         (P("p0577.jpg"), None, (0.42, 0.50, 1.00), F_CG),
    "diabo_corpo":   (P("p0577.jpg"), None, (0.33, 0.57, 0.55), F_CG),
    "diabo_rosto":   (P("p0577.jpg"), None, (0.32, 0.47, 0.17), F_CG),
    "diabo_mao":     (P("p0577.jpg"), None, (0.19, 0.43, 0.12), F_CG),
    "diabo_pes":     (P("p0577.jpg"), None, (0.33, 0.75, 0.26), F_CG),
    "diabo_tanga":   (P("p0577.jpg"), None, (0.33, 0.66, 0.20), F_CG),
    "espelho":       (P("espelho_576_577.jpg"), None, (0.50, 0.50, 1.00), F_CG),
}

# ---------- pinturas e gravuras (foto: recorte 16:9 com zoom lento) ----------
I = lambda n: str(IMG / n)
FOTOS = {
    "rudolf":     (I("rudolf_2.jpg"), 0.35, "Hans von Aachen, Rudolfo II (c. 1606–1608) · domínio público"),
    "rudolf2":    (I("rudolf_1.jpg"), 0.30, "Círculo de Hans von Aachen, Rudolfo II (1601) · domínio público"),
    "salao":      (I("praga_1.jpg"), 0.55, "Aegidius Sadeler, Salão Vladislav, castelo de Praga (1607) · domínio público"),
    "praga1649":  (I("praga_3.jpg"), 0.50, "Wenceslaus Hollar, Praga (1649) · domínio público"),
    "saque":      (I("saque_callot.jpg"), 0.50, "Jacques Callot, O saque de uma fazenda (1633) · Metropolitan Museum, domínio público"),
    "saque2":     (I("saque_callot2.jpg"), 0.50, "Jacques Callot, Saque e incêndio de uma aldeia (1636) · Metropolitan Museum, domínio público"),
    "cristina":   (I("cristina_nm1.jpg"), 0.30, "Rainha Cristina da Suécia · Nationalmuseum, Estocolmo, domínio público"),
    "cristina2":  (I("cristina_nm2.jpg"), 0.30, "Rainha Cristina da Suécia · Nationalmuseum, Estocolmo, domínio público"),
    "fogo":       (I("fogo_nm_claro.jpg"), 0.45, "J. F. Höckert, O incêndio do castelo de Estocolmo, 7 de maio de 1697 · Nationalmuseum, domínio público"),
    "ruinas":     (I("fogo1697_3.jpg"), 0.40, "O castelo depois do incêndio de 1697 · domínio público"),
    "escriba":    (I("escriba_1.jpg"), 0.45, "Monge no scriptorium, gravura (Lacroix) · domínio público"),
    "escriba2":   (I("escriba_2.jpg"), 0.45, "Monge escriba, bronze do século XII · Metropolitan Museum, domínio público"),
    "tentacao":   (I("diabo_2.jpg"), 0.50, "A tentação de Cristo pelo diabo, afresco do século XII · Metropolitan Museum, domínio público"),
    "durer":      (I("diabo_1.jpg"), 0.45, "Albrecht Dürer, O cavaleiro, a morte e o diabo (1513) · Metropolitan Museum, domínio público"),
    "fausto":     (I("diabo_3.jpg"), 0.50, "Fausto e Margarida (c. 1826–27) · Metropolitan Museum, domínio público"),
    "diabos":     (I("diabo_4.jpg"), 0.45, "Dois diabos, desenho · Art Institute of Chicago, domínio público"),
    "kb1929":     ("/home/user/mk/codex/kb/homem1929a.jpg", 0.45, "Funcionário com o Codex Gigas, Biblioteca Nacional da Suécia, 1929"),
    "kb1906":     ("/home/user/mk/codex/kb/estereo1906.jpg", 0.40, "Codex Gigas em foto estereoscópica de 1906 · Biblioteca Nacional da Suécia"),
    "fogo1697":   ("/home/user/mk/codex/kb/incendio1697.jpg", 0.50, "O incêndio do castelo de Estocolmo, gravura de 1697 · Biblioteca Nacional da Suécia"),
    "strindberg": ("/home/user/mk/codex/kb/strindberg.jpg", 0.30, "August Strindberg, autorretrato fotográfico (1886) · Biblioteca Nacional da Suécia"),
    "teofilo":    (I("teofilo.jpg"), 0.55, "A lenda de Teófilo, manuscrito do século XIV · Koninklijke Bibliotheek, domínio público"),
}

TITULO = ("A BÍBLIA DO DIABO", "O maior manuscrito medieval do mundo", ("doc", "diabo"))

T_ = {"ABERTURA": "vermelho", "O LIVRO DE VERDADE": "ambar", "QUEM ESCREVEU": "ambar", "O QUE TEM DENTRO": "verde",
      "A PÁGINA DO DIABO": "vermelho", "O DONO QUE NÃO DEVOLVEU": "petroleo", "O SAQUE": "vermelho", "O FOGO": "ambar",
      "A LENDA SE ESPALHA": "azul", "O QUE O DOCUMENTO PROVA": "petroleo", "FECHO": "vermelho"}
NOMES_CAP = {k: k for k in T_}

_M = pathlib.Path("/home/user/estudio-ia/05-biblioteca/musica/mixkit")
ESTILO = dict(cinema=True, tint=T_, dur_plano=4.0, zoom=0.045, nasce=4.0, nasce_abertura=0.4, brilho=0.0,
              cama=-24, golpe=-3, lufs=-16.0,
              trilha=[(_M / "echoes-andrew-ev.mp3", "ABERTURA", -15),
                      (_M / "piano-horror-francisco-alvear.mp3", "QUEM ESCREVEU", -17),
                      (_M / "tapis-eugenio-mininni.mp3", "A PÁGINA DO DIABO", -18),
                      (_M / "piano-horror-francisco-alvear.mp3", "O SAQUE", -17),
                      (_M / "echoes-andrew-ev.mp3", "O QUE O DOCUMENTO PROVA", -15)])
AVISO = "PÁGINAS ORIGINAIS DO CODEX GIGAS · PINTURAS E GRAVURAS DE DOMÍNIO PÚBLICO"

R = [
# ABERTURA — gancho: o objeto. Primeiro quadro: o diabo na página inteira, aproximando devagar (abertura segurada)
("Este livro pesa setenta e cinco quilos", Dc("lombada")), ("Cada página tem quase um metro de", Fo("kb1929")),
("E perto do fim, numa página inteira", Dc("diabo")),
("Diz a lenda que um monge foi", Fo("escriba") + NEVOA), ("Quando percebeu que não ia conseguir, chamou", Fo("diabos")),
("O diabo terminou o livro.", Dc("diabo_rosto")), ("E cobrou o preço.", PAPELFOGO),
("Hoje esse livro está numa vitrine da", Dc("capa")), ("E o que os documentos contam sobre", ESTANTE),
# O LIVRO DE VERDADE
("O nome oficial é Codex Gigas.", Dc("capa")), ("Quer dizer livro gigante.", Dc("lombada")),
("São trezentas e dez folhas de pergaminho", Dc("lado")), ("Cada folha mede oitenta e nove centímetros", Dc("texto")),
("É, até onde se sabe, o maior", Dc("biblia")),
("Agora olhe a letra.", Dc("texto")), ("Cada página tem duas colunas, com cento", Dc("texto")),
("As letras têm entre dois e meio", Dc("letras")), ("É uma letra minúscula para um livro", Dc("letras2")),
("E a biblioteca afirma, sem nenhuma dúvida", Dc("letras")), ("Uma mão só.", Fo("escriba2")),
("E um estilo de letra que já", Dc("letras2")), ("Quanto tempo isso levou?", TINTA), ("A própria biblioteca fez a conta.", Dc("texto")),
("Se o escriba escrevesse uma coluna por", Fo("escriba")), ("Se fosse um monge, com três horas", Fo("escriba2")),
("Somando o trabalho de riscar as linhas", Dc("texto")), ("Talvez trinta.", TINTA), ("Ou seja:", PAPEL), ("uma vida inteira.", PAPEL),
("É aqui que a lenda desmorona.", Dc("diabo")), ("Ninguém escreveu este livro numa noite.", Dc("letras")),
("Alguém passou a vida inteira escrevendo.", Fo("escriba")),
# QUEM ESCREVEU
("O livro não tem assinatura.", Dc("texto")), ("Mas tem pistas.", Dc("calendario")),
("No fim dele há um calendário, com", Dc("calendario")), ("São nomes tchecos.", Dc("novembro_alto")),
("O livro foi feito no Reino da", Fo("praga1649")), ("O calendário também entrega a data.", Dc("calendario")),
("Ele traz são Procópio, que só virou", Dc("novembro_alto")), ("Traz o bispo André de Praga, que", Dc("calendario")),
("E não traz o rei Otacar Primeiro", Dc("novembro")), ("Então o livro foi terminado entre mil", Dc("biblia_ini")),
("E no dia dez de novembro, há", Dc("novembro")), ("Hermano, com uma palavra em latim ao", Dc("novembro_alto")),
("Inclusus.", NEVOA), ("Fechado.", NEVOA),
("Foi esse nome que alimentou a lenda", Fo("escriba")), ("Mas a biblioteca explica o que a", Dc("novembro")),
("inclusus era o religioso que escolhia viver", Fo("escriba2") + NEVOA), ("Não há prova de que Hermano escreveu", Dc("texto")),
("É só o nome que combina com", Dc("diabo_rosto")),
# O QUE TEM DENTRO
("Metade do Codex Gigas é a Bíblia.", Dc("biblia")), ("A outra metade é o que um", Dc("biblia_ini")),
("Tem a história dos judeus escrita por", Dc("texto")), ("Uma enciclopédia inteira, de Isidoro de Sevilha.", Dc("letras2")),
("Um manual de medicina, que começa com", PAPEL), ("a vida é curta, a arte é", TINTA),
("Tem a primeira crônica da história da", Fo("praga1649")),
("E tem uma confissão.", Dc("confissao")), ("Cinco páginas em que um religioso lista", Dc("confissao2")),
("Essas cinco páginas ficam logo antes do", Dc("confissao") + Dc("diabo")),
("E logo depois do diabo vêm fórmulas", Dc("feitico")), ("Três encantamentos contra febre e doenças repentinas", Dc("feitico_det")),
("Uma delas fala com a febre como", Dc("feitico_det")), ("Chama a febre de Dino, diz que", Fo("diabos")),
("E tem uma ausência.", PAPEL), ("Algumas folhas foram cortadas do livro.", Dc("lado")),
("A biblioteca sabe o que havia nelas", Dc("biblia")), ("a Regra de São Bento, o manual", Fo("escriba")),
("Por que alguém cortou justamente essas páginas", Dc("lado")),
# A PÁGINA DO DIABO — momento de peso: planos longos
("Agora, a página.", Dc("diabo")), ("Na folha duzentos e noventa, o diabo", Dc("diabo_corpo")),
("Está agachado, com os braços para cima", Dc("diabo_corpo")), ("Tem quatro dedos em cada mão e", Dc("diabo_mao") + Dc("diabo_pes")),
("Veste uma tanga de arminho, a pele", Dc("diabo_tanga")), ("Da boca saem duas línguas vermelhas.", Dc("diabo_rosto")),
("A biblioteca chama atenção para uma coisa", Fo("tentacao")), ("o diabo aparece muito na arte medieval", Fo("tentacao") + Fo("durer")),
("Aqui, o inferno está vazio, a não", Dc("diabo")),
("E na página da frente, de propósito", Dc("jerusalem")), ("A Jerusalém celeste, cheia de torres e", Dc("jerusalem_det")),
("Aberto nesse ponto, o livro mostra as", Dc("espelho")),
("Tem mais um detalhe que você pode", Dc("confissao")), ("As páginas em volta do diabo são", Dc("confissao2") + Dc("feitico")),
("A explicação mais repetida é a luz.", FOSFORO), ("Durante séculos, quem abria o Codex Gigas", Dc("espelho")),
("Mas nenhum estudo de conservação publicado confirma", Dc("confissao")), ("O que se sabe é que o", Dc("capa")),
# O DONO QUE NÃO DEVOLVEU
("O primeiro dono conhecido do Codex Gigas", Dc("pag1")), ("E a gente só sabe disso por", Dc("pag1_alfabeto")),
("Na primeira página há uma anotação.", Dc("pag1")), ("Em mil duzentos e noventa e cinco", Dc("pag1")),
("No mesmo ano, ele foi comprado de", Dc("pag1_alfabeto")), ("O maior livro do mundo foi penhorado.", Dc("lombada")),
("Depois, passou trezentos anos circulando por mosteiros.", Fo("escriba") + NEVOA),
("Até que, em mil quinhentos e noventa", Fo("rudolf")), ("O imperador Rudolfo Segundo colecionava tudo", Fo("rudolf")),
("animais vivos e mortos, pinturas, esculturas", Fo("salao")), ("E se interessava por ocultismo.", Fo("diabos")),
("Pegou o Codex Gigas emprestado e levou", Fo("salao")), ("A biblioteca sueca escreve, com uma ironia", Fo("rudolf2")),
("ele, presumivelmente, não tinha intenção de", Fo("rudolf2")),
# O SAQUE — rajada
("Nunca devolveu.", Fo("rudolf")), ("Mas também não ficou com ele.", Fo("praga1649")),
("Dezesseis de julho de mil seiscentos e", Fo("praga1649")), ("Últimos meses da Guerra dos Trinta Anos.", Fo("saque2")),
("De madrugada, cem soldados suecos escalam a", Fo("saque2")), ("Logo três mil homens entram atrás deles.", Fo("saque")),
("O saque dura dois dias.", Fo("saque") + Fo("saque2")), ("E não é um saque às cegas.", Fo("saque")),
("Os soldados seguem um plano detalhado, e", PAPEL), ("No inventário estão centenas de livros.", ESTANTE),
("Entre eles, dois manuscritos famosos no mundo", Dc("biblia_ini")), ("a Bíblia de Prata e o Codex", Dc("lombada")),
("Em mil seiscentos e quarenta e nove", Fo("praga1649")), ("Vai para a coleção da rainha Cristina", Fo("cristina")),
("Quando Cristina abdicou do trono e se", Fo("cristina2")), ("O Codex Gigas ela deixou para trás.", Dc("capa")),
# O FOGO
("Sete de maio de mil seiscentos e", Fo("fogo1697")), ("O castelo real de Estocolmo, chamado Três", Fo("fogo")),
("A biblioteca do castelo tinha vinte e", ESTANTE), ("Sobraram seis mil livros e trezentos manuscritos.", PAPELFOGO),
("O Codex Gigas está entre os que", Dc("lado")), ("Porque alguém, no meio das chamas, jogou", Fo("fogo") + LAREIRA),
("Conta-se que o livro caiu em cima", Fo("fogo")), ("A própria biblioteca diz que essa parte", Fo("ruinas")),
("O que é certo é que a", Dc("lombada")), ("O livro do diabo sobreviveu à guerra", Fo("ruinas")),
("E a lenda só cresceu.", Dc("diabo_rosto")),
# A LENDA SE ESPALHA
("Em mil oitocentos e cinquenta e oito", ESTANTE), ("Viu os livros descendo das estantes e", ESTANTE),
("De manhã, encontraram o zelador encolhido debaixo", NEVOA), ("Segundo a anedota, ele nunca mais foi", Dc("diabo")),
("Nos anos de mil oitocentos e setenta", Fo("strindberg")), ("Tirou o livro da prateleira, acendeu fósforos", FOSFORO),
("E em mil oitocentos e setenta e", Fo("kb1906")), ("no dia de Ano-Novo, o zelador puxou", Dc("lombada")),
# O QUE O DOCUMENTO PROVA
("A biblioteca que guarda o Codex Gigas", Dc("texto")), ("Ela tem até uma origem conhecida.", Fo("teofilo")),
("É uma variação da lenda de Teófilo", Fo("teofilo")), ("A mesma história que, séculos depois, viraria", Fo("fausto")),
("E havia outra crença medieval por trás", Fo("escriba")), ("a de que escrever livros podia pagar", Dc("letras")),
("Um cronista inglês do século doze conta", Fo("escriba2")), ("E ele ganhou por uma letra.", Dc("letras2")),
("Então talvez a lenda tenha entendido tudo", Dc("diabo")), ("O diabo não escreveu este livro.", Dc("diabo_rosto")),
("Este livro talvez tenha sido escrito contra", Dc("jerusalem")), ("Uma vida inteira de trabalho, letra por", Dc("letras") + TINTA),
("E no meio de tudo, a página", Dc("espelho")),
# FECHO
("Se quiser ver com os próprios olhos", Dc("capa")), ("O livro mais famoso do diabo foi", Dc("diabo")),
("E ainda hoje ninguém sabe o nome", Dc("diabo_rosto")),
]

POOL = {c: Dc("texto", "letras") + PAPEL for c in T_}
POOL["O SAQUE"] = Fo("saque", "saque2", "praga1649")
POOL["O FOGO"] = Fo("fogo") + LAREIRA

KEY = [("Este livro pesa setenta e cinco quilos", "75 QUILOS"), ("O nome oficial é Codex Gigas", "CODEX GIGAS"),
       ("São trezentas e dez folhas de pergaminho", "310 FOLHAS"), ("As letras têm entre dois e meio", "2,5 A 3 MM"),
       ("Somando o trabalho de riscar as linhas", "20 A 30 ANOS"), ("Então o livro foi terminado entre mil", "1224–1230"),
       ("E no dia dez de novembro, há", "10 DE NOVEMBRO"), ("Na folha duzentos e noventa, o diabo", "FOLHA 290"),
       ("Em mil duzentos e noventa e cinco", "1295"), ("Até que, em mil quinhentos e noventa", "1594"),
       ("Dezesseis de julho de mil seiscentos e", "16 DE JULHO DE 1648"), ("Sete de maio de mil seiscentos e", "7 DE MAIO DE 1697"),
       ("Sobraram seis mil livros e trezentos manuscritos.", "24.500 → 6.000"), ("Nos anos de mil oitocentos e setenta", "AUGUST STRINDBERG")]
CARDS = [("uma vida inteira.", "UMA VIDA INTEIRA.", "branco"),
         ("O maior livro do mundo foi penhorado.", "PENHORADO.", "amarelo"),
         ("Este livro talvez tenha sido escrito contra ele.", "ESCRITO CONTRA ELE.", "vermelho")]
LISTA = []
