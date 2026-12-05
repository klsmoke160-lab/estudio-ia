"""Coleta para modelagem: acha os vídeos que mais passaram da média do próprio canal num tema (ou em canais
escolhidos) e junta título, números e capa de cada um numa pasta, pronta para a análise de 06-metodo/modelagem.md.

Uso:
  python3 scripts/video/modelar_canais.py <pasta_saida> --busca "en:codex gigas" --busca "pt:bíblia do diabo" [--este-ano] [--longos|--curtos]
  python3 scripts/video/modelar_canais.py <pasta_saida> --canal https://www.youtube.com/@AlgumCanal
  python3 scripts/video/modelar_canais.py <pasta_saida> --busca "pt:tema" --dias 21 --longos   (só os publicados nos últimos 21 dias)

Saídas na pasta:
  videos.json   todos os vídeos com views, mediana do canal e múltiplo (views ÷ mediana dos últimos 30 do canal)
  tabela.md     os 30 maiores múltiplos (com pelo menos 30 mil views), com título, canal, duração e link
  capas/        a capa de cada vídeo da tabela
  capas.jpg     folha com as capas da tabela, numeradas, com o múltiplo e as views

Limites (medidos em 12/2026):
  - o YouTube pede login para a ficha completa e para baixar o vídeo a partir deste servidor: a busca, o título,
    as views, a duração e a capa funcionam; a data exata e o vídeo em si, não. O vídeo vem do dono do canal.
  - a idade do vídeo ("há 2 sem.") vem da página de vídeos do canal; ela mostra só os cerca de 30 mais novos,
    o que basta para --dias até uns 60.
  - sem --extractor-args de idioma o YouTube traduz títulos estrangeiros para o inglês; por isso cada busca leva
    o idioma ("pt:", "es:", "en:").
"""
import argparse, json, re, pathlib, statistics as st, subprocess, sys, urllib.parse, urllib.request, concurrent.futures as cf

YT = str(pathlib.Path.home() / ".local/bin/yt-dlp")
FILTRO = {(False, None): None, (True, None): "EgIIBQ%3D%3D", (True, "longos"): "EgQIBRgC", (True, "curtos"): "EgQIBRgB",
          (False, "longos"): "EgIYAg%3D%3D", (False, "curtos"): "EgIYAQ%3D%3D",
          ("mes", None): "EgIIBA%3D%3D", ("mes", "longos"): "EgQIBBgC", ("mes", "curtos"): "EgQIBBgB"}

PAIS = {"pt": "BR", "en": "US", "es": "MX", "de": "DE", "fr": "FR", "it": "IT"}  # país da busca por idioma

def idades(cid, curtos=False):
    """Idade em dias de cada vídeo recente do canal, lida da página de vídeos (texto "há 2 sem.")."""
    url = f"https://www.youtube.com/channel/{cid}/{'shorts' if curtos else 'videos'}?hl=pt&gl=BR"
    try:
        h = urllib.request.urlopen(urllib.request.Request(url, headers={"Accept-Language": "pt-BR"}), timeout=60).read().decode()
    except Exception:
        return {}
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", h)
    if not m:
        return {}
    out = {}
    def walk(o):
        if isinstance(o, dict):
            l = o.get("lockupViewModel")
            if l and l.get("contentId"):
                t = re.search(r"há (\d+) (minuto|hora|dia|sem|m[eê]s|ano)", json.dumps(l.get("metadata", {}), ensure_ascii=False))
                if t:
                    out[l["contentId"]] = int(t.group(1)) * {"minuto": 0, "hora": 0, "dia": 1, "sem": 7, "mes": 30, "mês": 30, "ano": 365}[t.group(2)]
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk(json.loads(m.group(1)))
    return out

def run(url, n, lang):
    r = subprocess.run([YT, "--flat-playlist", "--dump-json", "--playlist-end", str(n), "--no-warnings",
                        "--extractor-args", f"youtube:lang={lang}", url], capture_output=True, text=True, timeout=240)
    out = []
    for l in r.stdout.splitlines():
        try: out.append(json.loads(l))
        except Exception: pass
    return out

def item(x, lang, origem):
    return dict(id=x["id"], lang=lang, origem=origem, titulo=x.get("title"), views=x.get("view_count"),
                canal=x.get("channel"), canal_id=x.get("channel_id"), dur=x.get("duration"))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("--busca", action="append", default=[])
    ap.add_argument("--canal", action="append", default=[]); ap.add_argument("--este-ano", action="store_true")
    g = ap.add_mutually_exclusive_group(); g.add_argument("--longos", action="store_true"); g.add_argument("--curtos", action="store_true")
    ap.add_argument("--por-busca", type=int, default=30); ap.add_argument("--min-views", type=int, default=30000)
    ap.add_argument("--dias", type=int, help="só vídeos publicados há no máximo N dias (usa o filtro 'este mês' da busca)")
    a = ap.parse_args()
    O = pathlib.Path(a.saida); (O / "capas").mkdir(parents=True, exist_ok=True)
    sp = FILTRO[("mes" if a.dias else a.este_ano, "longos" if a.longos else "curtos" if a.curtos else None)]
    V = {}
    for b in a.busca:
        lang, q = b.split(":", 1) if ":" in b[:4] else ("en", b)
        par = {"search_query": q}
        par.update(hl=lang, gl=PAIS.get(lang, "US"))
        url = "https://www.youtube.com/results?" + urllib.parse.urlencode(par) + (f"&sp={sp}" if sp else "")
        for x in run(url, a.por_busca, lang):
            if x.get("id") and x.get("view_count"): V.setdefault(x["id"], item(x, lang, "busca: " + q))
        print("busca", q, len(V), flush=True)
    for c in a.canal:
        for x in run(c.rstrip("/") + ("/shorts" if a.curtos else "/videos"), 60, "pt"):
            if x.get("id") and x.get("view_count"): V.setdefault(x["id"], item(x, "?", "canal: " + c))
        print("canal", c, len(V), flush=True)
    cids = {v["canal_id"] for v in V.values() if v["canal_id"] and (v["views"] or 0) >= a.min_views}
    def med(cid):
        vs = run(f"https://www.youtube.com/channel/{cid}/{'shorts' if a.curtos else 'videos'}", 30, "en")
        v = [x.get("view_count") for x in vs if x.get("view_count")]
        return cid, (st.median(v) if len(v) >= 5 else None)
    with cf.ThreadPoolExecutor(6) as ex: M = dict(ex.map(med, cids))
    for v in V.values():
        m = M.get(v["canal_id"]); v["mediana"] = m; v["mult"] = round(v["views"] / m, 1) if m and v["views"] else None
    if a.dias:
        cs = {v["canal_id"] for v in V.values() if v["canal_id"] and (v["views"] or 0) >= a.min_views}
        with cf.ThreadPoolExecutor(6) as ex: I = {}; [I.update(d) for d in ex.map(lambda c: idades(c, a.curtos), cs)]
        for v in V.values(): v["dias"] = I.get(v["id"])
        V = {k: v for k, v in V.items() if v["dias"] is not None and v["dias"] <= a.dias}
        print("dentro de", a.dias, "dias:", len(V), flush=True)
    json.dump(sorted(V.values(), key=lambda v: -(v["mult"] or 0)), open(O / "videos.json", "w"), ensure_ascii=False, indent=1)
    top = [v for v in sorted(V.values(), key=lambda v: -(v["mult"] or 0)) if v["mult"] and v["views"] >= a.min_views][:30]
    with open(O / "tabela.md", "w") as f:
        f.write("| # | Múltiplo | Views | Mediana do canal | Duração | Idade | Canal | Título |\n|---|---|---|---|---|---|---|---|\n")
        for k, v in enumerate(top, 1):
            dur = f"{int(v['dur'] // 60)}:{int(v['dur'] % 60):02d}" if v["dur"] else "?"
            esc = lambda t: (t or "").replace("|", "\\|")
            f.write(f"| {k} | {v['mult']}x | {v['views']:,} | {int(v['mediana']):,} | {dur} | "
                    f"{str(v['dias']) + ' d' if v.get('dias') is not None else '?'} | {esc(v['canal'])} | "
                    f"[{esc(v['titulo'])}](https://www.youtube.com/watch?v={v['id']}) |\n")
    for v in top:
        for q in ("maxresdefault", "hqdefault"):
            try:
                d = urllib.request.urlopen(f"https://i.ytimg.com/vi/{v['id']}/{q}.jpg", timeout=30).read()
                if len(d) > 5000: (O / "capas" / f"{v['id']}.jpg").write_bytes(d); break
            except Exception: pass
    args = []
    for k, v in enumerate(top, 1):
        p = O / "capas" / f"{v['id']}.jpg"
        if p.exists(): args += ["-label", f"{k}. {v['mult']}x · {v['views'] / 1e6:.2f} mi · {(v['canal'] or '')[:18]}", str(p)]
    if args:
        subprocess.run(["montage"] + args + ["-resize", "400x225!", "-tile", "3x", "-geometry", "+6+6", "-pointsize", "15",
                        "-background", "#111", "-fill", "white", str(O / "capas.jpg")], check=True)
    print(f"{len(V)} vídeos, {len(top)} na tabela -> {O}")

if __name__ == "__main__":
    main()
