"""Monta a narração do Short cortando frases da narração do dono (KikiVoice, já tratada) e gera as palavras com tempo para a legenda."""
import json, subprocess, pathlib
P = pathlib.Path(__file__).resolve().parents[1]
F = json.load(open(P / "audio/timeline_novo.json"))["frases"]; SRC = P / "narracao/narracao_tratada.wav"
# (índice da frase, pausa depois em s)
SEQ = [(3, .25), (5, .25), (6, .55), (7, .45), (8, .45), (30, .3), (31, .25), (32, .05), (33, .6), (16, .5), (117, .3), (118, .55),
       (89, .3), (90, .6), (84, .2), (85, .6), (122, .45), (123, .3), (124, 0)]
PAD0, PAD1 = 0.06, 0.14
pal, partes, t = [], [], 0.0
for k, (i, pausa) in enumerate(SEQ):
    f = F[i]; a = f["ini"] - PAD0; b = f["fim"] + PAD1; d = b - a
    seg = P / f"audio/short/f{k:02d}.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", str(SRC), "-af", f"afade=t=in:d=0.02,afade=t=out:st={d-0.04:.3f}:d=0.04,apad=pad_dur={pausa}", "-ar", "48000", "-ac", "1", str(seg)], check=True)
    partes.append(seg)
    ws = f["texto"].split(); ts = f["t"]; assert len(ws) == len(ts), (i, len(ws), len(ts))
    for j, (w, s) in enumerate(zip(ws, ts)):
        e = ts[j + 1] if j + 1 < len(ts) else f["fim"]
        pal.append(dict(text=w, startMs=int((t + s - a) * 1000), endMs=int((t + min(e, s + 1.0) - a) * 1000)))
    t += d + pausa
(P / "audio/short/lista.txt").write_text("".join(f"file '{x}'\n" for x in partes))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(P / "audio/short/lista.txt"), "-c:a", "pcm_s16le", str(P / "audio/short/narracao-short.wav")], check=True)
json.dump(pal, open(P / "audio/short/palavras.json", "w"), ensure_ascii=False)
print(f"{t:.2f} s")
