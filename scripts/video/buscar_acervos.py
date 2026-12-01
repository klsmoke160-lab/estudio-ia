"""Busca imagens e filmagens para um trecho de narração em vários acervos de uma vez e devolve a licença de cada resultado.

Uso:
  python3 scripts/video/buscar_acervos.py consultas.json saida.json
  python3 scripts/video/buscar_acervos.py --rapido "court jester painting" [acervos]   (imprime na tela)

consultas.json = [{"id":"t01","ia":["burning documents"],"img":["jester painting"],"mix":["fire"]}, ...]

Filmes:
  ia    = Internet Archive (filmes; tira as coleções de TV, que têm direitos de emissora)
  mix   = Mixkit (vídeos de banco com licença gratuita)
Imagens (busque em inglês; os museus respondem melhor ao nome do artista ou ao tema):
  wm    = Wikimedia Commons (licença lida dos metadados)
  met   = Metropolitan Museum, Nova York (só obras em domínio público)
  aic   = Art Institute of Chicago (só domínio público)
  cle   = Cleveland Museum of Art (só CC0)
  rijks = Rijksmuseum, Amsterdã (imagens de domínio público em CC0; conferir a página)
  loc   = Biblioteca do Congresso dos EUA (fotos e gravuras; direitos variam, conferir a página)
  wel   = Wellcome Collection (história da medicina e da ciência; tira as licenças não comerciais)
  eu    = Europeana (museus e arquivos europeus; só licenças reutilizáveis)
  ov    = Openverse (Flickr, museus e outros; só licenças que permitem uso comercial)
Sem chave, pelo Openverse, no lugar dos acervos com chave:
  smith = Smithsonian (12 museus e o arquivo do Smithsonian; CC0)
  foto  = StockSnap (fotos atuais em alta resolução; CC0) — no lugar de Pexels, Pixabay e Unsplash
  pd    = rawpixel (pinturas, gravuras e fotos antigas restauradas; CC0)
  mus   = Brooklyn Museum, Biblioteca Pública de Nova York, Galeria Nacional da Dinamarca, museus nórdicos e outros
  nasa  = NASA Image Library (domínio público, salvo marcas e pessoas identificáveis)
Com chave (gratuita; sem a chave, o acervo é pulado). Ver 02-ferramentas/acervos-de-imagem.md:
  si    = Smithsonian Open Access (CC0; chave injetada pela rede do ambiente no cabeçalho X-Api-Key)
  pex   = Pexels (fotos atuais; variável PEXELS_API_KEY)
  pix   = Pixabay (fotos e ilustrações atuais; variável PIXABAY_API_KEY)
  uns   = Unsplash (fotos atuais; variável UNSPLASH_ACCESS_KEY)
  dpla  = Biblioteca Digital Pública dos EUA (arquivos e museus americanos; variável DPLA_API_KEY)
  img   = atalho: roda todos os acervos de imagem de uma vez
"""
import json, os, re, sys, time, urllib.parse, urllib.request

UA = "RasuraResearch/1.0 (documentary research)"
def get(url, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
        except Exception as e:
            if k == tries - 1: return ""
            time.sleep(3 * (k + 1))

BOM = {"prelinger": "Prelinger (domínio público / CC0 indicado pelo acervo)", "universal_newsreels": "Universal Newsreels (domínio público nos EUA)",
       "FedFlix": "FedFlix (obra do governo dos EUA, domínio público)", "nasa": "NASA (domínio público)", "computerchronicles": None}
def ia(q, n=6):
    qq = f"({q}) AND mediatype:(movies) AND NOT collection:(tvarchive OR tvnews)"
    u = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": qq, "rows": n, "output": "json"}) + \
        "".join(f"&fl[]={f}" for f in ["identifier", "title", "year", "licenseurl", "collection", "rights", "downloads"])
    try: docs = json.loads(get(u))["response"]["docs"]
    except Exception: return []
    out = []
    for d in docs:
        col = d.get("collection", []); col = col if isinstance(col, list) else [col]
        lic = d.get("licenseurl") or ""
        nota = next((BOM[c] for c in col if BOM.get(c)), None)
        if not nota:
            nota = ("licença: " + lic) if lic else "SEM licença declarada: conferir antes de usar"
        out.append({"fonte": "Internet Archive", "titulo": d.get("title"), "ano": d.get("year"), "link": "https://archive.org/details/" + d["identifier"],
                    "colecao": ",".join(col[:3]), "direitos": nota, "rights": d.get("rights"), "downloads": d.get("downloads")})
    return out

def wm(q, n=6):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "generator": "search", "gsrsearch": q, "gsrnamespace": 6,
        "gsrlimit": n, "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "format": "json"})
    time.sleep(1.5)
    try: pages = json.loads(get(u))["query"]["pages"].values()
    except Exception: return []
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]; m = ii.get("extmetadata", {})
        val = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", ""))[:160]
        out.append({"fonte": "Wikimedia Commons", "titulo": p["title"], "link": ii.get("descriptionurl"), "arquivo": ii.get("url"),
                    "tamanho": f"{ii.get('width')}x{ii.get('height')}", "tipo": ii.get("mime"), "direitos": val("LicenseShortName"),
                    "autor": val("Artist"), "data": val("DateTimeOriginal"), "descricao": val("ImageDescription")})
    return out

def mix(q, n=6):
    h = get("https://mixkit.co/free-stock-video/" + urllib.parse.quote(q.replace(" ", "-")) + "/")
    links = list(dict.fromkeys(re.findall(r'href="(/free-stock-video/[a-z0-9-]+-\d+/)"', h)))[:n]
    return [{"fonte": "Mixkit", "titulo": l.split("/")[2].rsplit("-", 1)[0].replace("-", " "), "link": "https://mixkit.co" + l,
             "direitos": "Mixkit Stock Video Free License (uso comercial permitido, inclusive monetizado; não revender o clipe solto)"} for l in links]

def gj(url):
    try: return json.loads(get(url) or "null")
    except Exception: return None

def met(q, n=6):
    d = gj("https://collectionapi.metmuseum.org/public/collection/v1.1/search?" + urllib.parse.urlencode({"q": q, "hasImages": "true", "limit": 40}))
    out = []
    for oid in (d or {}).get("objectIDs") or []:
        o = gj(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}")
        if not o or not o.get("isPublicDomain") or not o.get("primaryImage"): continue
        out.append({"fonte": "Metropolitan Museum", "titulo": o.get("title"), "autor": o.get("artistDisplayName"), "data": o.get("objectDate"),
                    "link": o.get("objectURL"), "arquivo": o.get("primaryImage"), "direitos": "domínio público (Open Access do Met, CC0)"})
        if len(out) >= n: break
    return out

def aic(q, n=6):
    d = gj("https://api.artic.edu/api/v1/artworks/search?" + urllib.parse.urlencode({"q": q, "limit": 40,
           "fields": "id,title,image_id,is_public_domain,artist_display,date_display"}))
    out = []
    for x in (d or {}).get("data", []):
        if not x.get("is_public_domain") or not x.get("image_id"): continue
        out.append({"fonte": "Art Institute of Chicago", "titulo": x.get("title"), "autor": (x.get("artist_display") or "").split("\n")[0],
                    "data": x.get("date_display"), "link": f"https://www.artic.edu/artworks/{x['id']}",
                    "arquivo": f"https://www.artic.edu/iiif/2/{x['image_id']}/full/1686,/0/default.jpg", "direitos": "domínio público (CC0)"})
        if len(out) >= n: break
    return out

def cle(q, n=6):
    d = gj("https://openaccess-api.clevelandart.org/api/artworks/?" + urllib.parse.urlencode({"q": q, "cc0": 1, "has_image": 1, "limit": n}))
    out = []
    for x in (d or {}).get("data", []):
        im = (x.get("images") or {}); im = im.get("print") or im.get("web") or {}
        out.append({"fonte": "Cleveland Museum of Art", "titulo": x.get("title"), "data": x.get("creation_date"),
                    "autor": ", ".join(c.get("description", "") for c in (x.get("creators") or []))[:120],
                    "link": x.get("url"), "arquivo": im.get("url"), "direitos": x.get("share_license_status") or "CC0"})
    return out

def rijks(q, n=6):
    d = gj("https://data.rijksmuseum.nl/search/collection?" + urllib.parse.urlencode({"description": q, "imageAvailable": "true"}))
    out = []
    for it in ((d or {}).get("orderedItems") or [])[:n * 2]:
        try:
            req = urllib.request.Request(it["id"], headers={"User-Agent": UA, "Accept": "application/ld+json"})
            o = json.loads(urllib.request.urlopen(req, timeout=40).read())
        except Exception: continue
        s = json.dumps(o); img = re.findall(r'https://iiif\.micr\.io/[^"]+?/full/[^"]+?\.jpg', s)
        nomes = [x.get("content") for x in o.get("identified_by", []) if x.get("type") == "Name"]
        if not img: continue
        out.append({"fonte": "Rijksmuseum", "titulo": (nomes or ["?"])[0], "link": it["id"], "arquivo": img[0],
                    "direitos": "CC0 (imagens de domínio público do Rijksmuseum; conferir a página)"})
        if len(out) >= n: break
    return out

def loc(q, n=6):
    """Catálogo de fotos e gravuras (Prints & Photographs). A ficha de cada foto traz o aviso de direitos."""
    d = gj("https://www.loc.gov/pictures/search/?" + urllib.parse.urlencode({"q": q, "fo": "json", "c": n}))
    out = []
    for x in (d or {}).get("results", [])[:n]:
        im = (x.get("image") or {}).get("full")
        if not im: continue
        item = (x.get("links") or {}).get("item") or ""
        it = (gj(item.rstrip("/") + "/?fo=json") or {}).get("item", {}) if item else {}
        dr = (it.get("rights_information") or "").strip()
        out.append({"fonte": "Biblioteca do Congresso dos EUA", "titulo": x.get("title"), "data": x.get("created_published_date"),
                    "link": item, "arquivo": im if im.startswith("http") else "https:" + im,
                    "direitos": dr[:200] or "conferir 'Rights Advisory' na página"})
    return out

def wel(q, n=6):
    d = gj("https://api.wellcomecollection.org/catalogue/v2/images?" + urllib.parse.urlencode({"query": q, "pageSize": n}))
    out = []
    for x in (d or {}).get("results", []):
        loc_ = (x.get("locations") or [{}])[0]; lic = (loc_.get("license") or {})
        if "noncommercial" in (lic.get("label") or "").lower().replace("-", "").replace(" ", ""): continue   # NC não serve para vídeo monetizado
        info = loc_.get("url", "")
        out.append({"fonte": "Wellcome Collection", "titulo": (x.get("source") or {}).get("title"),
                    "link": "https://wellcomecollection.org/works/" + (x.get("source") or {}).get("id", ""),
                    "arquivo": info.replace("/info.json", "/full/1600,/0/default.jpg"), "direitos": lic.get("label") or "conferir"})
    return out

def eu(q, n=6):
    d = gj("https://api.europeana.eu/record/v2/search.json?" + urllib.parse.urlencode({"wskey": "api2demo", "query": q, "rows": n,
           "media": "true", "reusability": "open", "qf": "TYPE:IMAGE"}))
    out = []
    for x in (d or {}).get("items", []):
        out.append({"fonte": "Europeana", "titulo": (x.get("title") or ["?"])[0], "data": (x.get("year") or [""])[0],
                    "autor": (x.get("dataProvider") or [""])[0], "link": x.get("guid"),
                    "arquivo": (x.get("edmIsShownBy") or x.get("edmPreview") or [""])[0], "direitos": (x.get("rights") or [""])[0]})
    return out

def ov(q, n=6, fontes=None, rotulo="Openverse"):
    par = {"q": q, "page_size": n, "license_type": "commercial"}
    if fontes: par["source"] = ",".join(fontes)
    d = gj("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(par))
    out = []
    for x in (d or {}).get("results", []):
        lic = (x.get("license") or "").lower()
        nota = {"cc0": "CC0 (domínio público)", "pdm": "domínio público"}.get(lic) or \
               f"CC {lic.upper()} {x.get('license_version') or ''}".strip() + " (dar crédito ao autor)"
        out.append({"fonte": f"{rotulo}/{x.get('source') or '?'}", "titulo": x.get("title"), "autor": x.get("creator"),
                    "link": x.get("foreign_landing_url"), "arquivo": x.get("url"), "tamanho": f"{x.get('width')}x{x.get('height')}",
                    "direitos": nota})
    return out

# Substitutos sem chave, pelo Openverse (API oficial e aberta), separados por fonte
SMITH = ["smithsonian_national_museum_of_natural_history", "smithsonian_american_history_museum", "smithsonian_portrait_gallery",
         "smithsonian_air_and_space_museum", "smithsonian_institution_archives", "smithsonian_american_art_museum",
         "smithsonian_african_american_history_museum", "smithsonian_postal_museum", "smithsonian_cooper_hewitt_museum",
         "smithsonian_freer_gallery_of_art", "smithsonian_hirshhorn_museum", "smithsonian_gardens"]
MUSEUS = ["brooklynmuseum", "nypl", "smk", "digitaltmuseum", "finnish_heritage_agency", "museumsvictoria", "bib_gulbenkian"]
def smith(q, n=6):
    r = ov(q, n, SMITH, "Smithsonian (via Openverse)")
    for x in r: x["arquivo"] = re.sub(r"&max=\d+", "", x.get("arquivo") or "")   # sem o limite de 1024 px
    return r
def foto(q, n=6):
    r = ov(q, n, ["stocksnap"], "StockSnap (via Openverse)")
    for x in r: x["direitos"] += "; o arquivo é a prévia de 960 px: a resolução cheia se baixa na página do link"
    return r
pd = lambda q, n=6: ov(q, n, ["rawpixel"], "rawpixel domínio público (via Openverse)")
mus = lambda q, n=6: ov(q, n, MUSEUS, "Museus (via Openverse)")

def nasa(q, n=6):
    d = gj("https://images-api.nasa.gov/search?" + urllib.parse.urlencode({"q": q, "media_type": "image"}))
    out = []
    for x in ((d or {}).get("collection") or {}).get("items", [])[:n]:
        m = (x.get("data") or [{}])[0]; i = m.get("nasa_id", "")
        out.append({"fonte": "NASA", "titulo": m.get("title"), "data": (m.get("date_created") or "")[:10],
                    "link": f"https://images.nasa.gov/details/{i}", "arquivo": f"https://images-assets.nasa.gov/image/{i}/{i}~orig.jpg",
                    "direitos": "domínio público (NASA); não usar logotipo nem sugerir apoio da NASA"})
    return out

def gjh(url, cab):
    try:
        req = urllib.request.Request(url, headers=dict({"User-Agent": UA}, **cab))
        return json.loads(urllib.request.urlopen(req, timeout=40).read())
    except Exception: return None

AVISADO = set()
def chave(var):
    v = os.environ.get(var, "").strip()
    if not v and var not in AVISADO:
        AVISADO.add(var); print(f"  ({var} não configurada: acervo pulado)", file=sys.stderr)
    return v

def si(q, n=6):
    # a chave é posta pela rede do ambiente (cabeçalho X-Api-Key); o Open Access só devolve itens CC0
    d = gj("https://api.si.edu/openaccess/api/v1.0/search?" + urllib.parse.urlencode({"q": f'{q} AND online_media_type:"Images"', "rows": n * 2}))
    out = []
    for x in (((d or {}).get("response") or {}).get("rows") or []):
        dn = (x.get("content") or {}).get("descriptiveNonRepeating") or {}
        md = ((dn.get("online_media") or {}).get("media") or [{}])[0]
        if not md.get("content"): continue
        out.append({"fonte": "Smithsonian", "titulo": x.get("title"), "link": dn.get("record_link"), "arquivo": md.get("content"),
                    "autor": (dn.get("data_source") or ""), "direitos": "CC0 (Smithsonian Open Access)"})
        if len(out) >= n: break
    return out

def pex(q, n=6):
    k = chave("PEXELS_API_KEY")
    if not k: return []
    d = gjh("https://api.pexels.com/v1/search?" + urllib.parse.urlencode({"query": q, "per_page": n}), {"Authorization": k})
    return [{"fonte": "Pexels", "titulo": x.get("alt"), "autor": x.get("photographer"), "link": x.get("url"),
             "arquivo": (x.get("src") or {}).get("original"), "tamanho": f"{x.get('width')}x{x.get('height')}",
             "direitos": "Pexels License (uso comercial sem crédito obrigatório)"} for x in (d or {}).get("photos", [])]

def pix(q, n=6):
    k = chave("PIXABAY_API_KEY")
    if not k: return []
    d = gj("https://pixabay.com/api/?" + urllib.parse.urlencode({"key": k, "q": q, "per_page": max(3, n), "safesearch": "true"}))
    return [{"fonte": "Pixabay", "titulo": x.get("tags"), "autor": x.get("user"), "link": x.get("pageURL"),
             "arquivo": x.get("largeImageURL"), "tamanho": f"{x.get('imageWidth')}x{x.get('imageHeight')}",
             "direitos": "Pixabay Content License (uso comercial sem crédito obrigatório)"} for x in (d or {}).get("hits", [])[:n]]

def uns(q, n=6):
    k = chave("UNSPLASH_ACCESS_KEY")
    if not k: return []
    d = gjh("https://api.unsplash.com/search/photos?" + urllib.parse.urlencode({"query": q, "per_page": n}), {"Authorization": "Client-ID " + k})
    return [{"fonte": "Unsplash", "titulo": x.get("alt_description"), "autor": (x.get("user") or {}).get("name"),
             "link": (x.get("links") or {}).get("html"), "arquivo": (x.get("urls") or {}).get("full"),
             "direitos": "Unsplash License (uso comercial; dar crédito ao fotógrafo é pedido)"} for x in (d or {}).get("results", [])]

def dpla(q, n=6):
    k = chave("DPLA_API_KEY")
    if not k: return []
    d = gj("https://api.dp.la/v2/items?" + urllib.parse.urlencode({"q": q, "page_size": n * 2, "api_key": k, "sourceResource.type": "image"}))
    out = []
    for x in (d or {}).get("docs", []):
        sr = x.get("sourceResource") or {}; tit = sr.get("title"); tit = tit[0] if isinstance(tit, list) else tit
        dr = x.get("rights") or (sr.get("rights") or [""]); dr = dr[0] if isinstance(dr, list) else dr
        if not x.get("object"): continue
        out.append({"fonte": "DPLA/" + ((x.get("provider") or {}).get("name") or "?"), "titulo": tit, "link": x.get("isShownAt"),
                    "arquivo": x.get("object"), "direitos": dr or "conferir a página do acervo de origem"})
        if len(out) >= n: break
    return out

FUNC = {"ia": ia, "wm": wm, "mix": mix, "met": met, "aic": aic, "cle": cle, "rijks": rijks, "loc": loc, "wel": wel, "eu": eu, "ov": ov, "nasa": nasa,
        "si": si, "pex": pex, "pix": pix, "uns": uns, "dpla": dpla,
        "smith": smith, "foto": foto, "pd": pd, "mus": mus}
IMAGENS = ["met", "aic", "cle", "rijks", "loc", "wel", "eu", "smith", "mus", "pd", "foto", "ov", "nasa", "wm"]
# os acervos com chave só entram no atalho "img" quando a chave existe
IMAGENS += [k for k, v in (("si", None), ("pex", "PEXELS_API_KEY"), ("pix", "PIXABAY_API_KEY"), ("uns", "UNSPLASH_ACCESS_KEY"),
            ("dpla", "DPLA_API_KEY")) if v and os.environ.get(v)]

def buscar(c):
    r = []
    for k, f in FUNC.items():
        qs = list(c.get(k, [])) + (list(c.get("img", [])) if k in IMAGENS else [])
        for q in qs:
            try: r += [dict(x, consulta=q) for x in f(q)]
            except Exception as e: print(f"  {k}: falhou ({e})", flush=True)
    return r

if __name__ == "__main__":
    if sys.argv[1] == "--rapido":
        acervos = sys.argv[3].split(",") if len(sys.argv) > 3 else IMAGENS
        for x in buscar({k: [sys.argv[2]] for k in acervos}):
            print(f"[{x['fonte']}] {x.get('titulo')} | {x.get('data') or ''} | {x.get('direitos')}\n    {x.get('arquivo') or x.get('link')}")
        sys.exit()
    cons = json.load(open(sys.argv[1])); res = {}
    for c in cons:
        r = buscar(c)
        res[c["id"]] = r; print(c["id"], len(r), flush=True)
    json.dump(res, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
