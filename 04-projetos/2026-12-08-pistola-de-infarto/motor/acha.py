"""Acha uma frase no Vol. 1 das audiências do Comitê Church (1975) (pdftotext -bbox) e devolve página + caixas de marca-texto por linha, em pixels a DPI."""
import re, html, json, sys, pathlib
DPI=200; K=DPI/72
SRC=pathlib.Path("/home/user/mk/pist/pdf/bbox.html")
_P=None
def paginas():
    global _P
    if _P: return _P
    t=SRC.read_text(); _P=[]
    for pg in re.findall(r"<page[^>]*>(.*?)</page>",t,flags=re.S):
        ws=[(float(a),float(b),float(c),float(d),html.unescape(w)) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',pg)]
        _P.append(ws)
    return _P
nz=lambda s: re.sub(r"[^a-z0-9]","",s.lower().replace("’","'"))
def acha(frase, pagina=None):
    alvo=[nz(w) for w in frase.split() if nz(w)]
    for pi,ws in enumerate(paginas(),1):
        if pagina and pi!=pagina: continue
        tok=[nz(w[4]) for w in ws]
        for i in range(len(tok)):
            if tok[i:i+len(alvo)]==alvo:
                sel=ws[i:i+len(alvo)]; linhas=[]
                for w in sel:
                    if linhas and abs(linhas[-1][1]-w[1])<3: L=linhas[-1]; L[2]=max(L[2],w[2]); L[3]=max(L[3],w[3]); L[0]=min(L[0],w[0])
                    else: linhas.append([w[0],w[1],w[2],w[3]])
                return pi,[[round(a*K),round(b*K),round(c*K),round(d*K)] for a,b,c,d in linhas]
    return None,None
if __name__=="__main__":
    for f in sys.argv[1:]: print(f,"->",acha(f))
