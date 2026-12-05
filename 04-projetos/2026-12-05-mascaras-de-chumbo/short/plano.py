"""Filmagens de clima ficam quase pretas no corte 9:16 com a cor do Short (conferido na v1): só velas, documentos e fotos.
Plano do Short das máscaras de chumbo: frases cortadas da narração do dono (KikiVoice) por short/cortar_audio.py,
documentos e filmagens do plano do vídeo longo (motor/plano.py). Fotos das vítimas: Wikimedia Commons, domínio público."""
import importlib.util, pathlib
_s = importlib.util.spec_from_file_location("plano_longo", pathlib.Path(__file__).resolve().parents[1] / "motor/plano.py"); PL = importlib.util.module_from_spec(_s); _s.loader.exec_module(PL)
I = "/home/user/mk/mascaras/img/"
for k in ("dupla", "miguel", "manoel"): PL.D[k + "_v"] = (I + k + "_v.jpg", None, (0.5, 0.42, 0.95), PL.F_V)
PL.D["e24_passagens"] = (PL.P24, [[410, 1985, 745, 2006], [100, 2012, 740, 2034], [100, 2040, 168, 2062]], None, PL.F24)   # "duas passagens… (não utilizadas)"
Dc, MATA, LUA, NEVOA, PAPEL, VELAS = PL.Dc, PL.MATA, PL.LUA, PL.NEVOA, PL.PAPEL, PL.VELAS
AUDIO = "audio/short/narracao-short.wav"; PALAVRAS = "audio/short/palavras.json"
CORRIGE = {}
VERMELHO = {"mascara", "mascaras", "chumbo", "ritual", "drogas", "mortos", "seita", "capsula", "morreram"}
VERDE = {"passagens", "voltar", "terceiro", "marte", "sinal"}
AVISO = "PÁGINAS ORIGINAIS DO CORREIO DA MANHÃ (1966) · FILMAGENS ILUSTRATIVAS"
BEATS = [
 (0.0,   Dc("e24_capsulas"), "vermelho"),            # ingerir cápsula, aguardar sinal, máscara
 (3.7,   Dc("dupla_v"), "ambar"),                     # dois homens mortos no alto de um morro
 (10.4,  Dc("e30_mascaras"), "ambar"),                # máscaras de chumbo
 (15.9,  Dc("e24_passagens"), "ambar"),               # passagens de volta, nenhuma usada
 (23.0,  Dc("miguel_v"), "ambar"),                     # ou seja, pretendiam voltar
 (26.8,  Dc("e27_colab"), "petroleo"),                # o terceiro homem
 (33.2,  Dc("e30_marte"), "petroleo"),                # Marte
 (36.4,  Dc("e27_ritual"), "vermelho"),               # o ritual
 (38.9,  VELAS, "vermelho"),                          # locais ermos
 (41.1,  Dc("e27_drogas"), "vermelho"),               # ritual e drogas
 (45.0,  Dc("e27_titulo"), "vermelho"),               # só o além resolve
 (49.7,  VELAS, "vermelho"),                          # se era uma seita
 (53.5,  Dc("manoel_v"), "ambar"),                    # dois morreram
 (55.9,  Dc("e27_colab"), "petroleo"),                # o terceiro sabia
]
ETIQUETAS = [
 (3.9, 10.2, "NITERÓI · AGOSTO DE 1966", "Morro do Vintém"),
 (16.1, 22.8, "2 PASSAGENS DE VOLTA", "nenhuma usada"),
 (27.0, 33.0, "O TERCEIRO HOMEM", "Élcio Correia Gomes"),
 (45.2, 49.5, "27 DE OUTUBRO DE 1966", "Correio da Manhã, p. 11"),
]
MUSICA = ("/home/user/estudio-ia/05-biblioteca/musica/mixkit/echoes-andrew-ev.mp3", -20)
LUFS = -14.0; CARTAO = 2.4
