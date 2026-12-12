"""Gera o texto do DarkPlanner a partir do roteiro-completo.txt, com pausas <break>.

Pausa de 0,8 s depois de frase com 4 palavras ou menos, 0,5 s nas outras e 1,5 s entre capítulos.
Tira o que o DarkPlanner lê mal ("!" no meio de frase, apóstrofo).
Uso: python3 motor/darkplanner.py [--leve] CAP_INICIO [CAP_FIM_EXCLUSIVO] > saida.txt   (nomes de capítulo do roteiro; vazio = tudo)
--leve: pausa só entre capítulos (1,2 s); a voz parava demais com uma pausa por frase (dono, 10/12).
PRONUNCIA: grafia só para a voz (a legenda usa o roteiro com o nome certo).
"""
import re, sys, pathlib
LEVE = "--leve" in sys.argv; sys.argv = [a for a in sys.argv if a != "--leve"]
P = pathlib.Path(__file__).resolve().parent.parent
caps = []; cur = None
for l in (P / "roteiro-completo.txt").read_text().split("\n"):
    l = l.strip()
    if not l: continue
    if l.startswith("#"): cur = [l[1:].strip(), []]; caps.append(cur); continue
    cur[1].append(l)
nomes = [c[0] for c in caps]
PRONUNCIA = {"San Francisco Chronicle": "San Francisco Crônicol", "U.S. Marshals": "iú és Márchals", "Marshals": "Márchals", "Popular Mechanics": "Pópiular Mecânics", "Clint Eastwood": "Clint Ístud", "Golden Gate": "Gôlden Gueit", "Cronkhite": "Crônkait", "Norefjell": "Nórefiel", "Anglin": "Ênglin", "Clarence": "Clérens", "Allen West": "Álen Uést", "West": "Uést", "Morris": "Mórris", "Bennett": "Bénet", "Price": "Práice", "Brizzi": "Brízi", "ilha Angel": "ilha Ênjel", "John": "Djón"}
a = nomes.index(sys.argv[1]) if len(sys.argv) > 1 else 0
b = nomes.index(sys.argv[2]) if len(sys.argv) > 2 else len(caps)
out = []
for i, (nome, linhas) in enumerate(caps[a:b]):
    if i: out.append('<break time="1.2s"/>' if LEVE else '<break time="1.5s"/>')
    for l in linhas:
        l = l.replace("Illuminatus!", "Illuminatus").replace("'", "")
        for k, v in PRONUNCIA.items(): l = l.replace(k, v)
        if LEVE: out.append(l); continue
        fr = re.split(r"(?<=[.?!])\s+", l)
        out.append(" ".join(f + (' <break time="0.8s"/>' if len(f.split()) <= 4 else ' <break time="0.5s"/>') for f in fr))
print("\n".join(out))
