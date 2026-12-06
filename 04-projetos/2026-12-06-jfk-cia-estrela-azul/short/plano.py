"""Plano do Short do JFK: o gancho do vídeo longo (parte 1 do roteiro), na voz Davi do ElevenLabs já gerada
(audio/eleven-davi-partes-1-a-10.mp3, 0 a 55,15 s). Só documentos e a foto de Oswald, sem filmagens.
Documentos: /home/user/mk/jfk/docs-png (ver docs/LISTA.md). Caixas em pixels da imagem; as páginas 30 e 31 ganharam 1000 px de margem de papel em cima (*-pad.jpg) para o trecho grifado não deixar faixa preta no quadro."""
from types import SimpleNamespace
G = "/home/user/mk/jfk/docs-png/"; I = "/home/user/mk/jfk/img/"
REL = "Relatório da força-tarefa da Câmara dos EUA, 30/11/2026"
D = {
 "p30_mark": (G + "relatorio-p30-maturing-pad.jpg", [[995, 1254, 1295, 1296]], None, REL + ", p. 30"),
 "p30_linha": (G + "relatorio-p30-maturing-pad.jpg", [[240, 1254, 1450, 1296]], None, REL + ", p. 30"),
 "oswald": (I + "oswald_v.jpg", None, (0.5, 0.40, 0.95), "Polícia de Dallas, 1963 (domínio público)"),
 "limo": (I + "limo_v.jpg", None, (0.5, 0.42, 0.95), "Comissão Warren, prova CE 697 (Arquivo Nacional dos EUA)"),
 "kennedy": (I + "kennedy_v.jpg", None, (0.5, 0.40, 0.95), "Casa Branca, retrato oficial (domínio público)"),
 "capa_rel": (G + "relatorio-capa.jpg", None, (0.5, 0.30, 0.80), REL),
 "p31_angleton": (G + "relatorio-p31-angleton-pad.jpg", [[985, 1487, 1740, 1529], [370, 1535, 455, 1577], [620, 1583, 686, 1625]], None, REL + ", p. 31"),
 "alias": (G + "joannides-1963-01-17.jpg", [[535, 672, 782, 700]], None, "CIA, memorando de 17/01/1963 (C07176723, liberado em 2025)"),
 "permit": (G + "joannides-1963-01-23-permit.jpg", [[368, 756, 1045, 782]], None, "CIA, memorando de 23/01/1963 (C07172804, liberado em 2025)"),
}
PL = SimpleNamespace(D=D, CENAS={}, RAW={}, PRE={})
def Dc(k): return [("doc", k)]
AUDIO = "audio/short/narracao-short.wav"; PALAVRAS = "audio/short/palavras.json"
CORRIGE = {"fusileiro": "fuzileiro", "andanosas": "enganosas"}
VERMELHO = {"morto", "secreto", "falsas", "enganosas", "falso", "duvidava", "desconhecido"}
VERDE = {"carteira", "motorista", "apareceu"}
AVISO = "DOCUMENTOS DA CIA E DO RELATÓRIO DA CÂMARA DOS EUA"
BEATS = [
 (0.0,  Dc("p30_mark"), "ambar"),       # seis semanas antes (primeiro quadro: o telegrama grifado)
 (1.9,  Dc("limo"), "ambar"),           # John Kennedy ser morto em Dallas
 (3.5,  Dc("p30_linha"), "ambar"),      # seis oficiais assinaram um telegrama secreto
 (8.4,  Dc("oswald"), "ambar"),         # Lee Harvey Oswald
 (10.2, Dc("p30_mark"), "ambar"),       # efeito de amadurecimento
 (15.7, Dc("oswald"), "ambar"),         # praticamente um desconhecido
 (21.5, Dc("p30_linha"), "ambar"),      # liberado inteiro em 2017
 (26.6, Dc("capa_rel"), "ambar"),       # o relatório de 2026
 (34.9, Dc("kennedy"), "ambar"),        # os arquivos do caso Kennedy
 (38.4, Dc("p31_angleton"), "ambar"),   # três chefes deram versões falsas
 (46.1, Dc("alias"), "ambar"),          # nome falso; duvidava que existisse
 (51.6, Dc("permit"), "ambar"),         # a carteira de motorista
]
ETIQUETAS = [
 (3.6, 8.2, "CIA · OUTUBRO DE 1963", "telegrama sobre Oswald"),
 (26.8, 34.7, "30 DE NOVEMBRO DE 2026", "relatório da Câmara dos EUA"),
 (46.3, 51.4, "HOWARD MARK GEBLER", "o nome falso"),
 (51.8, 55.1, "CARTEIRA Nº 2385261", "23 de janeiro de 1963"),
]
MUSICA = ("/home/user/estudio-ia/05-biblioteca/musica/mixkit/echoes-andrew-ev.mp3", -20)
LUFS = -14.0; CARTAO = 2.4
