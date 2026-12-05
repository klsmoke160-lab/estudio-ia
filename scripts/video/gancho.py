"""Separa o gancho (o primeiro minuto) de vídeos de referência para a análise de 06-metodo/modelagem.md (camada 3).

Uso (da raiz do estúdio, para achar o faster-whisper do projeto):
  uv run python scripts/video/gancho.py <pasta_saida> video1.mp4 [video2.mp4 ...] [--seg 60]

Saídas na pasta, por vídeo:
  <nome>.wav        o primeiro minuto de áudio
  <nome>_quadros.jpg  um quadro a cada 3 s nos primeiros 30 s, com o tempo escrito
  ganchos.txt       para cada vídeo: em que segundo a voz entra e o texto falado em blocos de 10 s

Limite: o YouTube bloqueia baixar vídeo e legenda deste servidor. O arquivo vem do dono (ou de um computador
dele ligado ao Remote Control).
"""
import argparse, pathlib, subprocess

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("saida"); ap.add_argument("videos", nargs="+"); ap.add_argument("--seg", type=int, default=60)
    a = ap.parse_args()
    O = pathlib.Path(a.saida); O.mkdir(parents=True, exist_ok=True)
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    txt = []
    for v in a.videos:
        n = pathlib.Path(v).stem
        wav = O / f"{n}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-t", str(a.seg), "-ac", "1", "-ar", "16000", str(wav)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-t", "30", "-vf",
                        "fps=1/3,scale=480:-2,drawtext=text='%{pts\\:hms}':x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=5x2:padding=4",
                        "-frames:v", "1", str(O / f"{n}_quadros.jpg")], check=True)
        seg, _ = m.transcribe(str(wav), language="pt", word_timestamps=True, vad_filter=False)
        ws = [w for s in seg for w in s.words]
        cab = (f"===== {n} | voz entra em {ws[0].start:.1f}s" if ws else f"===== {n} | sem voz"); txt.append(cab); print(cab, flush=True)
        bloco = {}
        for w in ws: bloco.setdefault(int(w.start // 10) * 10, []).append(w.word.strip())
        txt += [f"  {k:>2}-{k + 10}s: {' '.join(bloco[k])}" for k in sorted(bloco)]
    (O / "ganchos.txt").write_text("\n".join(txt) + "\n")
    print("->", O / "ganchos.txt")

if __name__ == "__main__":
    main()
