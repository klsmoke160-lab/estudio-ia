# JFK: a CIA, a "estrela azul" e o que os arquivos provam

> Data: 2026-12-06 · Tipo: projeto · Status: v1 montada (`render/jfk-cia-v1.mp4`, 24:47, -16 LUFS); aguardando o dono assistir

**Resumo:** documentário longo do Rasura (cerca de 34 min, 4.409 palavras, 14 capítulos) sobre o papel da CIA e a teoria de Israel ("estrela azul") na morte de John F. Kennedy. A base é o relatório da força-tarefa da Câmara dos EUA de 30/11/2026 e as cartas de Kennedy sobre o reator de Dimona. Achado central: a CIA acompanhava Oswald desde 1959 e três chefes dela deram versões falsas, mas nenhum documento mostra participação no crime; sobre Israel, a crise de Dimona é real e a ligação com o assassinato não tem documento.

Pesquisa completa, com páginas e citações: [03-referencias/analises/2026-12-06-jfk-cia-israel.md](../../03-referencias/analises/2026-12-06-jfk-cia-israel.md).

## Critério de pronto

- Formato e duração: 16:9, 1920×1080, cerca de 34 min (o dono pediu 30; o capítulo das teorias, pedido depois, somou 4 min).
- Onde publica: YouTube, canal Rasura.
- Motor: `scripts/video/doc_motor.py` (formato de cinema, -16 LUFS; números em `06-metodo/regras.md`).
- Narração: feita pelo dono no DarkPlanner com as pausas de `roteiro-darkplanner-pausas.txt` (`narracao/darkplanner-original.mp3`, 24:09; tratada em `narracao/narracao_tratada.wav`, 24:47). As partes de 1000 caracteres para o KikiVoice ficaram como alternativa.
- Duração real: 24:47 (a voz do DarkPlanner é mais rápida que a estimativa de 34 min).
- Pronto quando: o vídeo for montado com a narração do dono e conferido do começo ao fim, com capa (principal + teste), título e descrição.

## Checklist

- [x] 1. Ideia e critério de pronto
- [x] 2. Roteiro (`roteiro-completo.txt`)
- [x] 3. Narração (dono, DarkPlanner; conferida contra o roteiro, todas as frases presentes)
- [x] 4. Aprovação do áudio (o dono mandou o arquivo e pediu para montar)
- [x] 5. Documentos, fotos e filmagens com licença (`docs/LISTA.md`)
- [x] 6. Capa por referência (`render/capa-A.jpg` e `capa-B.jpg`)
- [x] 7. Trilha e sound design (3 músicas do Mixkit, 274 efeitos)
- [x] 8. Montagem (`motor/plano.py`: 408 planos, 220 de documento e 188 de filme)
- [ ] 9. Revisão e entrega
- [ ] 10. Aprendizados registrados

## Gancho (regra em `06-metodo/ganchos.md`)

1. **O telegrama (escolhido):** "Seis semanas antes de John Kennedy ser morto em Dallas, seis oficiais da CIA assinaram um telegrama secreto sobre um ex-fuzileiro naval chamado Lee Harvey Oswald." Primeiro quadro: o telegrama, com "maturing effect" grifado de amarelo.
2. **O memorando:** "Três dias depois da morte de Kennedy, antes de qualquer investigação, um homem do governo escreveu: o público precisa se convencer de que Oswald foi o assassino." Volta no capítulo 2 e fecha o vídeo.
3. **O homem que não existia:** "Por quarenta e sete anos, a CIA disse que duvidava que um oficial chamado Howard existisse. Em 2025 apareceu a carteira de motorista dele." Vira a promessa no fim da abertura e o capítulo "Howard".

O 1 ganhou porque é a contradição mais direta do tema (a CIA dizia não conhecer Oswald) e cabe numa frase só. Os outros dois entram no vídeo.

## Estrutura

| # | Capítulo | O que prova | Documento na tela |
|---|---|---|---|
| 0 | Abertura | Telegrama, relatório de 2026, Howard, a teoria de Israel | Telegrama; capa do relatório |
| 1 | Dallas | O crime, Oswald, Ruby | Foto oficial do desfile (domínio público, se achada) |
| 2 | O público precisa se convencer | Memorando Katzenbach; Dulles na Comissão Warren | Memorando; relatório Warren |
| 3 | O homem que a CIA não conhecia | Oswald vigiado de 1959 a 1963 | Ficha 201 de Oswald; rubrica de Jane Roman |
| 4 | As respostas dos chefes | Helms e Angleton; planos contra Castro | Transcrição de Angleton (1978) |
| 5 | Howard | Joannides, DRE, a carteira falsa | Carteira "Howard Gebler"; frase do relatório |
| 6 | O psiquiatra de Ruby | Jolyon West e o MKULTRA | Memorando de 1956 (se liberado) |
| 7 | O prefeito de Dallas | Memorando Schlesinger; os Cabell | Memorando Schlesinger |
| 8 | A cabeça | Parkland, HSCA 1979, NAS 1982 | Página do HSCA; audiência de 2025 |
| 9 | A guerra da narrativa | Despacho 1035-960; "acobertamento benigno" | Despacho |
| 10 | As outras teorias | Segundo atirador, homem do guarda-chuva, três vagabundos, máfia, Cuba, Johnson, Vietnã, a edição de Ford | Foto do guarda-chuva e dos vagabundos (se houver em domínio público); NSAM 263; relatório HSCA |
| 11 | A estrela azul | Cartas de Dimona; origem da teoria | Cartas de 1963 (FRUS / NSArchive) |
| 12 | Por que só agora | Lei de 1992, ordem de 2025 | Lei; relatório |
| 13 | O que dá para afirmar | Recado de RFK; o que está e o que não está provado | Memorando Bolshakov (se público) |

## Cuidados

- O capítulo de Israel é de **teoria checada**: as cartas de Dimona são reais; a ligação com o crime não tem documento; a origem é um livro denunciado como antissemita. Nada de "Israel matou Kennedy" em título, capa ou descrição.
- A CIA: dizer "mentiu sobre Oswald", nunca "a CIA matou Kennedy". O relatório diz que a evidência não mostra participação no crime.
- Imagens: documentos e fotos do governo dos EUA são domínio público. Zapruder, AP e jornais de Dallas têm dono: não usar.
