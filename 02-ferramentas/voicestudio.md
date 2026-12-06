# VoiceStudio (OmniVoice)

> Data: 2026-12-06 · Tipo: guia · Status: removido

**Resumo:** **removido em 06/12/2026 a pedido do dono** (ele prefere o KikiVoice). Este doc fica como registro. Era um estúdio de voz local, de código aberto (fork do dono em `klsmoke160-lab/VoiceStudio`, original `debpalash/VoiceStudio`). Aqui foi instalado só o **motor OmniVoice**, que clona uma voz a partir de 10 a 15 s de referência e gera fala em português no próprio servidor, sem custo.

- **Como acessar:** linha de comando `omnivoice-infer`, rodando no servidor do Claude Code na nuvem, só na CPU.
- **Instalação:**
  - Código: `/home/user/klsmoke160-lab/voicestudio`, versão 0.5.9-beta.1, clone raso do fork.
  - Ambiente: `/home/user/clone/.venv`. É o ambiente que era do Chatterbox, aproveitado porque já tinha o PyTorch 2.6 só para CPU. O Chatterbox foi desinstalado e o modelo dele apagado, liberando 3 GB.
  - Comandos de instalação: `uv pip install "transformers>=5.10.0" accelerate soundfile pydub numpy`, depois `uv pip install --no-deps -e /home/user/klsmoke160-lab/voicestudio`.
  - Modelo `k2-fsa/OmniVoice` (3,3 GB) em `/dev/shm/hf`. Esse lugar fica na memória RAM: o disco estava quase cheio e precisa de espaço para renderizar os vídeos. **Some se o servidor reiniciar.** Para baixar de novo: `HF_HOME=/dev/shm/hf /home/user/clone/.venv/bin/python -c "from huggingface_hub import snapshot_download; snapshot_download('k2-fsa/OmniVoice')"`.
  - O app completo **não** foi instalado: nem a interface Electron nem o servidor com transcrição, dublagem e separação de voz. Ele precisa de tela e de vários GB de dependências que não cabem no disco daqui. No computador do dono, o app completo se instala pelo instalador do site do projeto.
- **Credenciais:** nenhuma.
- **Comandos mais usados:**

```bash
HF_HOME=/dev/shm/hf HF_HUB_OFFLINE=1 /home/user/clone/.venv/bin/omnivoice-infer \
  --text "Texto a falar." --language pt --device cpu \
  --ref_audio /home/user/clone/ref/kiki_ref.wav \
  --ref_text "Miguel José Viana e Manoel Pereira da Cruz, técnicos em eletrônica, casados, com a vida financeira arrumada. A polícia achou que tinham morrido três dias antes, no dia dezessete." \
  --output saida.wav
```

  - A referência `kiki_ref.wav` tem 14 s da narração do KikiVoice no vídeo das máscaras de chumbo. O `--ref_text` precisa ser o texto exato do que se ouve na referência.
  - Opções: `--num_step` (padrão 32; menos passos é mais rápido e pode perder qualidade), `--speed` e `--guidance_scale` (padrão 2,0).
- **Pegadinhas:**
  - **Licença:** o código é AGPL-3.0, que permite uso comercial. Mas os **pesos do modelo OmniVoice são CC-BY-NC**, que **não** permite uso comercial, segundo o cartão do modelo e o `docs/model-credits.md` do projeto. O codificador de áudio tem licença própria (Boson / Llama 3). Para um canal monetizado, não usar sem resolver a licença.
  - **Velocidade na CPU:** cerca de 12 s de processamento por segundo de áudio. A frase de teste, de 20 s, levou 4 min. O roteiro do JFK inteiro (34 min) levaria umas 7 horas.
  - "CIA" sai certo escrito "CIA", sem grafia especial.
- **Log:**
  - 2026-12-06: instalado o motor, e o teste com o começo do roteiro do JFK saiu com o texto 100% correto na transcrição (`jfk-cia-estrela-azul/audio/teste-voicestudio-omnivoice.mp3`).
  - 2026-12-06: **removido a pedido do dono.** Foram apagados o código (`/home/user/klsmoke160-lab/voicestudio`), o modelo em `/dev/shm/hf` e o ambiente `/home/user/clone/.venv`, que tinha o PyTorch e era o antigo ambiente do Chatterbox. Para reinstalar, siga os passos acima. O ambiente precisa ser recriado com o PyTorch só para CPU (comando em `voz.md`).
