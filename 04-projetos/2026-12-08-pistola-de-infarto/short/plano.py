"""Plano do Short da pistola de infarto: trechos da própria narração do vídeo longo (narracao_tratada.wav),
recortados e emendados em audio/short/narracao-short.wav (45 s). Gancho: a arma na mesa do Senado na 1.ª frase;
o fim resolve a promessa com o nome que a internet deu à arma. Documentos e fotos vêm do plano do vídeo longo (motor/plano.py)."""
import importlib.util, pathlib
_spec = importlib.util.spec_from_file_location("plano_longo", pathlib.Path(__file__).resolve().parents[1] / "motor/plano.py")
PL = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(PL)
PL.D["colby_v"] = ("/home/user/mk/pist/img/colby_v.jpg", None, (0.5, 0.42, 1.0), "William Colby, diretor da CIA (1973-1976)")
def C(f, t): return [("clip", f, t)]
def Dc(*k): return [("doc", x) for x in k]
AUDIO = "audio/short/narracao-short.wav"; PALAVRAS = "audio/short/palavras.json"
CORRIGE = {"autópcia": "autópsia", "mesa,": "mesa.", "corrigiu.": "corrigiu:"}
VERMELHO = {"assassinato", "arma", "séria", "infarto", "atingido", "percebido", "autópsia"}
VERDE = {"bateria", "dardo", "pistola"}
AVISO = "DOCUMENTOS ORIGINAIS DO SENADO DOS EUA"
BEATS = [
 (0.0,  Dc("colby_v"), "vermelho"),       # Numa sala do Senado americano, o diretor da CIA colocou uma pistola em cima da mesa
 (2.6,  Dc("mira"), "ambar"),           # pistola (a mira redonda, "a normal .45")
 (4.8,  Dc("bateria"), "ambar"),        # bateria escondida no cabo; disparava um dardo
 (9.9,  Dc("percep"), "ambar"),         # dardo especial, entrar no corpo sem ser percebido
 (16.5, Dc("autopsia"), "ambar"),       # apareceria numa autópsia?
 (21.9, Dc("percebe"), "ambar"),        # não haveria como perceber
 (25.1, Dc("assass"), "ambar"),         # Então o senador disse: instrumento de assassinato
 (31.7, Dc("colby_v"), "vermelho"),       # o diretor da CIA corrigiu
 (33.9, Dc("seria"), "ambar"),          # é uma arma. Uma arma muito séria.
 (37.9, C("BW51", 340), "vermelho"),    # quase 50 anos depois, virou lenda (filme de arquivo)
 (42.8, Dc("coracao"), "ambar"),        # a pistola de infarto da CIA
]
ETIQUETAS = [
 (0.1, 4.7, "SENADO DOS EUA", "16 de setembro de 1975"),
 (16.6, 24.9, "TRANSCRIÇÃO OFICIAL", "Comitê Church, vol. 1, p. 17"),
 (33.9, 37.7, "\"A VERY SERIOUS WEAPON\"", "William Colby, diretor da CIA"),
]
MUSICA = ("/home/user/estudio-ia/05-biblioteca/musica/mixkit/piano-horror-francisco-alvear.mp3", -20)
LUFS = -14.0; CARTAO = 2.4
