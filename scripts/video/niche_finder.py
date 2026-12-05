"""Niche finder: acha canais NOVOS (primeiro vídeo há N dias ou menos) que já performam bem com vídeos longos,
num nicho definido por termos de busca em vários idiomas.

Uso:
  python3 scripts/video/niche_finder.py <pasta_saida> [--dias 21] [--min-views 10000] [--idiomas pt,es,en,de,fr]
          [--termos arquivo.txt] [--por-busca 40]

Como funciona:
  1. Busca no YouTube cada termo do nicho (TERMOS abaixo ou --termos) no país do idioma, ordenado por visualizações,
     só vídeos deste mês, duas vezes: 4 a 20 min e mais de 20 min.
  2. Para cada canal que apareceu com um vídeo de pelo menos --min-views, abre a página pública de vídeos do canal:
     inscritos, total de envios, vídeos longos com views e idade.
  3. Fica o canal que: tem o vídeo longo mais antigo com no máximo --dias de idade (o "primeiro vídeo"), tem menos
     de 30 vídeos longos (senão não dá para ver o primeiro), não é canal de Shorts (Shorts ≤ --max-shorts do total)
     e tem pelo menos um vídeo longo com --min-views.

Saídas na pasta: canais.json, tabela.md (por idioma, do melhor vídeo para baixo), capas/ e capas.jpg (a capa do
melhor vídeo de cada canal, numerada como na tabela).

Limites:
  - A data de criação do canal não aparece na página pública. "Primeiro vídeo" = o vídeo longo mais antigo ainda
    público. Canal antigo que apagou ou escondeu os vídeos velhos passa como novo: conferir o canal antes de modelar.
  - A idade vem arredondada pelo YouTube ("3 weeks ago" vale de 21 a 27 dias).
  - A busca lê os números em inglês ("youtube:lang=en"): com lang=fr ou de o yt-dlp lê "68 k vues" como 68.
  - Não detecta imagem de IA: olhar a folha capas.jpg e marcar na análise (regra do dono: Rasura não usa IA).
"""
import argparse, base64, concurrent.futures as cf, json, pathlib, re, statistics as st, subprocess, urllib.parse, urllib.request

YT = str(pathlib.Path.home() / ".local/bin/yt-dlp")
PAIS = {"pt": "BR", "en": "US", "es": "MX", "de": "DE", "fr": "FR"}
TERMOS = {
    "pt": ["documentário mistério", "segredos ocultos", "história sombria", "documentos secretos", "mistério não resolvido",
           "o que realmente aconteceu", "desapareceu sem deixar rastro", "arquivos secretos", "a verdade escondida", "acidente aéreo documentário", "segunda guerra documentário", "caso não resolvido", "lenda amaldiçoada"],
    "es": ["documental misterio", "secretos ocultos", "historia oscura", "documentos secretos", "misterio sin resolver",
           "lo que realmente pasó", "desapareció sin dejar rastro", "archivos desclasificados", "la verdad oculta", "accidente aéreo documental", "segunda guerra documental", "caso sin resolver", "leyenda maldita"],
    "en": ["mystery documentary", "hidden secrets", "dark history", "declassified documents", "unsolved mystery",
           "what really happened", "vanished without a trace", "secret files", "the hidden truth", "air crash documentary", "ww2 documentary", "cold case documentary", "cursed legend"],
    "de": ["Mystery Doku", "verborgene Geheimnisse", "dunkle Geschichte", "geheime Akten", "ungelöstes Rätsel",
           "was wirklich geschah", "spurlos verschwunden", "Geheimakte", "die verborgene Wahrheit", "Flugzeugabsturz Doku", "Zweiter Weltkrieg Doku", "ungelöster Kriminalfall", "Katastrophe Doku", "wahre Geschichte Doku"],
    "fr": ["documentaire mystère", "secrets cachés", "histoire sombre", "documents secrets", "mystère non résolu",
           "ce qui s'est vraiment passé", "disparu sans laisser de trace", "archives secrètes", "la vérité cachée", "crash avion documentaire", "seconde guerre mondiale documentaire", "affaire non élucidée", "catastrophe documentaire", "enquête documentaire", "légende maudite"],
}
# títulos que denunciam canal fora do nicho (drama de ficção, filme completo, jogo, esporte)
FORA = re.compile(r"full movie|【|drama|novela|\bCEO\b|millionaire|millonario|milionário|billionaire|ex-wife|\bGTA\b|recap|"
                  r"\blore\b|minecraft|fortnite|roblox|resident evil|tennis|futebol|fútbol|bitcoin|revenge|steven seagal|denzel", re.I)
# palavras do nicho: pelo menos NICHO_MIN dos títulos longos do canal precisam ter uma
NICHO = re.compile(r"myst|mist[eé]r|segred|secret|geheim|ocult|hidden|verborg|cach[eé]|verdad|truth|wahrheit|v[ée]rit|"
                   r"histor|geschicht|\bcaso|\bcase\b|\bfall\b|affaire|desapare|disappear|vanish|verschwund|disparu|"
                   r"document|doku|archiv|\bfiles\b|akte|dossier|declass|desclas|enigm|r[äa]tsel|[ée]nigme|\bdark|oscur|sombri|"
                   r"sombre|dunkl|proibid|prohib|forbidden|verboten|interdit|crim|verbrechen|assassin|murder|\bmord|lenda|leyenda|"
                   r"legend|l[ée]gende|\bufo|ovni|ancient|antig|antik|ancien|guerra|\bwar\b|krieg|guerre|nazi|\bcia\b|\bfbi\b|"
                   r"maldi|cursed|verflucht|maudit|inexplic|unexplain|unerkl|real(ly|mente)|wirklich|vraiment|realmente|fatal|trag[eé]d|"
                   r"queda|crash|absturz|cat[áa]strof|katastroph|desastre|disaster|catastroph|ungl[üu]ck|naufr|shipwreck|"
                   r"untergang|expedi|sobreviv|surviv|[üu]berleb|survi|acident|accident|unfall|morre|morto|muert|death|\btod\b|\bmorts?\b", re.I)
NICHO_MIN = 0.4
STOP = {
    "pt": "o os as do da dos das não um uma com por para que é foi ele ela isso como quando você seu sua".split(),
    "es": "el los las del una por para que es fue él ella esto como cuando qué su sus lo porque".split(),
    "en": "the of and to is what why how that this he she they his her who you are were".split(),
    "de": "der die das und ist nicht ein eine was wie mit den dem im zu auf er sie warum wer".split(),
    "fr": "le les des et est une du qui pas ce cette il elle pourquoi comment dans sur au aux".split(),
}

def lingua(titulos):
    """Idioma dominante dos títulos do canal pelas palavras curtas mais comuns; None se não for latino."""
    txt = " ".join(titulos).lower()
    letras = [c for c in txt if c.isalpha()]
    if not letras or sum(c.isascii() or c in "áàâãéêíóôõúçñäöüßèëïîûœ" for c in letras) / len(letras) < 0.9:
        return None
    pal = re.findall(r"[a-zà-ÿß]+", txt)
    pts = {l: sum(p in set(w) for p in pal) for l, w in STOP.items()}
    return max(pts, key=pts.get) if max(pts.values()) else None

def sp(dur):  # ordenar por visualizações; este mês; só vídeo; duração 3 = 4-20 min, 2 = mais de 20 min
    return base64.b64encode(bytes([0x08, 0x03, 0x12, 0x06, 0x08, 0x04, 0x10, 0x01, 0x18, dur])).decode()

def busca(lang, q, n):
    url = "https://www.youtube.com/results?" + urllib.parse.urlencode({"search_query": q, "hl": lang, "gl": PAIS[lang]})
    out = []
    for dur in (3, 2):
        r = subprocess.run([YT, "--flat-playlist", "--dump-json", "--playlist-end", str(n), "--no-warnings",
                            "--extractor-args", "youtube:lang=en", url + "&sp=" + urllib.parse.quote(sp(dur))],
                           capture_output=True, text=True, timeout=240)
        for l in r.stdout.splitlines():
            try: out.append(json.loads(l))
            except Exception: pass
    return out

def num(t):
    t = (t or "").replace(",", "").strip()
    m = re.match(r"([\d.]+)\s*([KMB]|thousand|million|billion)?", t, re.I)
    if not m: return 0
    mult = {"k": 1e3, "thousand": 1e3, "m": 1e6, "million": 1e6, "b": 1e9, "billion": 1e9}.get((m.group(2) or "").lower(), 1)
    return int(float(m.group(1)) * mult)

def idade(t):
    m = re.search(r"(\d+)\s*(second|minute|hour|day|week|month|year)", t or "")
    if not m: return None
    return int(m.group(1)) * {"second": 0, "minute": 0, "hour": 0, "day": 1, "week": 7, "month": 30, "year": 365}[m.group(2)]

def canal(cid):
    url = f"https://www.youtube.com/channel/{cid}/videos?hl=en&gl=US"
    try:
        h = urllib.request.urlopen(urllib.request.Request(url, headers={"Accept-Language": "en-US"}), timeout=60).read().decode()
        d = json.loads(re.search(r"var ytInitialData = (\{.*?\});</script>", h).group(1))
    except Exception:
        return None
    meta = d.get("metadata", {}).get("channelMetadataRenderer", {})
    lab = re.search(r'"accessibilityLabel":"([^"]*subscribers?[^"]*)"', h)
    lab = lab.group(1) if lab else ""
    subs = num(re.search(r"([\d.,]+(?: thousand| million)?) subscriber", lab).group(1)) if "subscriber" in lab else 0
    tot = re.search(r'subscribers?(?:, |"\},\{"text":\{"content":")([\d,]+) videos?"', h)
    tot = int(tot.group(1).replace(",", "")) if tot else None
    vids = []
    def walk(o):
        if isinstance(o, dict):
            l = o.get("lockupViewModel")
            if l and l.get("contentId"):
                partes = []
                def w2(x):
                    if isinstance(x, dict):
                        if "metadataParts" in x: partes.extend(p.get("accessibilityLabel") or p.get("text", {}).get("content", "") for p in x["metadataParts"])
                        for v in x.values(): w2(v)
                    elif isinstance(x, list):
                        for v in x: w2(v)
                w2(l.get("metadata", {}))
                tit = l.get("metadata", {}).get("lockupMetadataViewModel", {}).get("title", {}).get("content", "")
                views = next((num(p) for p in partes if "view" in p), 0)
                ida = next((idade(p) for p in partes if idade(p) is not None), None)
                vids.append(dict(id=l["contentId"], titulo=tit, views=views, dias=ida))
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(d)
    return dict(canal_id=cid, nome=meta.get("title"), url=meta.get("vanityChannelUrl") or f"https://www.youtube.com/channel/{cid}",
                inscritos=subs, envios=tot, longos=vids)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--dias", type=int, default=21); ap.add_argument("--min-views", type=int, default=10000)
    ap.add_argument("--idiomas", default="pt,es,en,de,fr"); ap.add_argument("--termos", help="arquivo com linhas 'idioma:termo'")
    ap.add_argument("--por-busca", type=int, default=40); ap.add_argument("--max-shorts", type=float, default=0.25)
    ap.add_argument("--reusar", action="store_true", help="não busca de novo: refiltra o brutos.json da pasta")
    a = ap.parse_args()
    O = pathlib.Path(a.saida); (O / "capas").mkdir(parents=True, exist_ok=True)
    langs = a.idiomas.split(",")
    if a.reusar:
        B = json.load(open(O / "brutos.json")); achados, C = B["achados"], B["canais"]
    else:
        achados, C = buscar_tudo(a, langs, O)
    filtrar(a, langs, O, achados, C)

def buscar_tudo(a, langs, O):
    termos = [(l, t) for l in langs for t in TERMOS[l]]
    if a.termos:
        termos = [tuple(x.split(":", 1)) for x in pathlib.Path(a.termos).read_text().splitlines() if ":" in x]
    achados = {}  # canal_id -> idioma da busca
    def um(lt):
        l, t = lt; return l, t, busca(l, t, a.por_busca)
    with cf.ThreadPoolExecutor(4) as ex:
        for l, t, res in ex.map(um, termos):
            for x in res:
                if x.get("channel_id") and (x.get("view_count") or 0) >= a.min_views and (x.get("duration") or 0) >= 240:
                    achados.setdefault(x["channel_id"], l)
            print(f"{l}: {t} -> {len(achados)} canais", flush=True)
    with cf.ThreadPoolExecutor(8) as ex:
        C = [c for c in ex.map(canal, achados) if c]
    json.dump(dict(achados=achados, canais=C), open(O / "brutos.json", "w"), ensure_ascii=False)
    return achados, C

def filtrar(a, langs, O, achados, C):
    ok = []
    for c in C:
        c["idioma"] = achados[c["canal_id"]]
        L = [v for v in c["longos"] if v["dias"] is not None]
        if not L or len(c["longos"]) >= 30 or not c["envios"] or c["envios"] > 45: continue
        c["lingua"] = lingua([v["titulo"] for v in L])
        c["nicho"] = round(sum(bool(NICHO.search(v["titulo"])) for v in L) / len(L), 2)
        c["primeiro_dias"] = max(v["dias"] for v in L)
        c["shorts"] = max(0, (c["envios"] or len(L)) - len(c["longos"]))
        tot = c["shorts"] + len(c["longos"])
        c["melhor"] = max(L, key=lambda v: v["views"])
        c["mediana"] = int(st.median(v["views"] for v in L))
        c["acima"] = sum(v["views"] >= a.min_views for v in L)
        c["views_por_inscrito"] = round(c["mediana"] / c["inscritos"], 2) if c["inscritos"] else None
        if (c["primeiro_dias"] <= a.dias and c["melhor"]["views"] >= a.min_views and c["shorts"] <= a.max_shorts * tot
                and not FORA.search(" ".join(v["titulo"] for v in L)) and c["lingua"] in langs and c["nicho"] >= NICHO_MIN):
            c["idioma"] = c["lingua"]
            ok.append(c)
    ok.sort(key=lambda c: -c["melhor"]["views"])
    json.dump(ok, open(O / "canais.json", "w"), ensure_ascii=False, indent=1)
    esc = lambda t: (t or "").replace("|", "\\|")
    nomes = {"pt": "Português", "es": "Espanhol", "en": "Inglês", "de": "Alemão", "fr": "Francês"}
    with open(O / "tabela.md", "w") as f:
        f.write(f"Canais novos (primeiro vídeo longo há até {a.dias} dias), sem Shorts, com pelo menos um vídeo de "
                f"{a.min_views:,} views. {len(C)} canais conferidos, {len(ok)} passaram.\n")
        k = 0
        for l in langs:
            G = [c for c in ok if c["idioma"] == l]
            f.write(f"\n## {nomes.get(l, l)} ({len(G)})\n\n| # | Canal | Inscritos | Vídeos longos | 1º vídeo | Mediana | Vídeos ≥ mín. | Melhor vídeo |\n|---|---|---|---|---|---|---|---|\n")
            for c in G:
                k += 1; c["n"] = k; m = c["melhor"]
                f.write(f"| {k} | [{esc(c['nome'])}]({c['url']}) | {c['inscritos']:,} | {len(c['longos'])} | há {c['primeiro_dias']} d | "
                        f"{c['mediana']:,} | {c['acima']} | [{esc(m['titulo'])}](https://www.youtube.com/watch?v={m['id']}) ({m['views']:,}) |\n")
    args = []
    for c in sorted(ok, key=lambda c: c["n"]):
        p = O / "capas" / f"{c['melhor']['id']}.jpg"
        for q in ("maxresdefault", "hqdefault"):
            try:
                b = urllib.request.urlopen(f"https://i.ytimg.com/vi/{c['melhor']['id']}/{q}.jpg", timeout=30).read()
                if len(b) > 5000: p.write_bytes(b); break
            except Exception: pass
        if p.exists():
            args += ["-label", f"{c['n']}. {c['idioma']} · {c['melhor']['views'] / 1e3:.0f} mil · {(c['nome'] or '')[:20]}", str(p)]
    if args:
        subprocess.run(["montage"] + args + ["-resize", "400x225!", "-tile", "3x", "-geometry", "+6+6", "-pointsize", "15",
                        "-background", "#111", "-fill", "white", str(O / "capas.jpg")], check=True)
    print(f"{len(C)} canais conferidos, {len(ok)} novos performando -> {O}")

if __name__ == "__main__":
    main()
