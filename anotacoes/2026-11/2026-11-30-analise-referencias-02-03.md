# Análise quadro a quadro das referências 02 e 03 e comparação com o Rasura

> Data: 2026-11-30 · Tipo: anotação · Status: encerrada

**Resumo:** o dono reenviou cinco vídeos (referências 02, 03, 05 e 06) e pediu análise quadro a quadro das edições. A 05 e a 06 já tinham análise completa desde 15/11; a 02 e a 03 só tinham as medições automáticas e foram analisadas agora, com o mesmo método. O último vídeo do Rasura foi medido com as mesmas ferramentas e comparado às quatro. O dono pediu só a análise: nenhum vídeo foi reeditado e o motor não foi alterado.

## O que ficou pronto

- `03-referencias/analises/2026-11-30-referencia-02-hector-rp.md`
- `03-referencias/analises/2026-11-30-referencia-03-dark-academy.md`
- `03-referencias/analises/2026-11-30-comparacao-edicao-referencias-x-rasura.md`, com as falhas do motor em ordem de importância e o que mudar em cada uma.
- Medições do vídeo dos testes biológicos em `03-referencias/medicoes/meu_testes_biologicos_v1/`.

## O que aprendi

- **O que mais denuncia a edição automática não é o ritmo médio, é a sincronia:** 64% dos cortes do Rasura caem numa pausa da voz (4,3 vezes o acaso), porque o motor troca a imagem a cada frase do roteiro. Nas referências, o corte segue a ideia (02 e 05) ou o som (03 e 06).
- **A abertura do Rasura é o trecho mais rápido do vídeo** (24 cortes por minuto nos primeiros 45 s); três das quatro referências abrem devagar (5 a 11 por minuto).
- **Nenhuma referência legenda o narrador.** A legenda corrida é uma escolha do Rasura, não do gênero.
- **Conferir a transcrição antes de afirmar.** Escrevi que a 02 não tinha narrador; a transcrição mostrou um narrador em ligações curtas e num bloco de opinião no fim. Corrigido no documento.
- **O medidor de texto do editonny confunde textura de pintura com letra:** acusou 54% de texto na 03, que não tem nenhum. Conferir nas folhas de contato.
- **Para medir um vídeo meu, as palavras podem vir da timeline de alinhamento** (`audio/timeline_novo.json`), sem rodar o Whisper de novo.

## Próximo passo

Quando o dono quiser, aplicar no motor a ordem da seção 4 da comparação, começando pelo corte preso à palavra.
