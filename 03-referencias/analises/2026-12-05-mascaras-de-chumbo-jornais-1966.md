# Caso das máscaras de chumbo nos jornais de 1966 e 1967

> Data: 2026-12-05 · Tipo: análise · Status: concluída

**Resumo:** leitura de 29 edições do Correio da Manhã de agosto a outubro de 1966 e de uma de agosto de 1967 sobre o caso das máscaras de chumbo (Niterói). Os jornais nunca chamam o grupo de "seita". Eles falam de "experiências" e, em 27/10/1966, de um "ritual" com cápsulas inventadas pelos próprios técnicos, contado por Élcio Correia Gomes, que participava das mesmas experiências.

## Onde estão os documentos

- Internet Archive, itens `CorreioDaManha_RJ_<ano>_<número>` (cópias da Hemeroteca Digital da Biblioteca Nacional, sem licença declarada). Texto em `<id>_djvu.txt`, PDF em `<id>.pdf`.
- Numeração: 22343 = 05/02/1966; 22505 = 17/08/1966; 22511 = 24/08/1966; 22566 = 27/10/1966; 22821 = 27/08/1967. Não há edição às segundas.
- A Hemeroteca Digital (memoria.bn.gov.br) recusa acesso deste servidor (403).

## Linha do tempo pelo jornal

| Data | Edição, página | O que diz |
|---|---|---|
| 24/08/1966 | 22511, p. 5 | "Morte de técnicos em eletrônica no RJ ainda é enigma". Miguel José Viana e Manoel Pereira da Cruz, de Campos, casados, situação financeira boa. Notas: cápsulas, estar no local às 16h30, máscaras, "o sinal". Cr$ 157 mil num saco plástico amarrado na roupa de Miguel; duas passagens Niterói–Campos sem uso. Família fala em Cr$ 4 milhões para comprar carro. Garrafa comprada num bar perto da Rua Gastão Gonçalves. Delegado Idovan Ferreira e comissário Oscar Nunes não acharam aparelho no morro |
| 30/08/1966 | 22516, capa | Elso (Élcio) Correia Gomes, preso em Campos, diz que os dois "faziam experiências para falar com o planeta Marte". Amigo de Manoel, ex-aluno de Miguel. Hipóteses: latrocínio, espiões, descarga elétrica, baixo espiritismo, Marte |
| 31/08/1966 | 22517, p. 11 | Élcio levado ao morro, "sem mostrar a mínima emoção". Corpos achados por menores que caçavam passarinhos |
| 01/09/1966 | 22518, p. 11 | "Polícia crê que espiritismo gerou morte de técnicos". Chefes de terreiro ouvidos; general Caio Miranda (ioga) fala em telepatia; legista Alberto Farah critica necropsia e enterro apressado |
| 03/09/1966 | 22520, p. 8 | Espionagem e Marte abandonados; Marte teria vindo de Élcio "para tumultuar" |
| 04/09/1966 | 22521, p. 12 | "Máscaras: legista nada sabe da morte". Cerca de 2.000 reações, nenhuma positiva; Farah admite asfixia mecânica |
| 08/09/1966 | 22524, p. 10 | Versão de roubo ("suadouro") de um informante; delegado Eraldo Gomes inclinado a crer. Não se confirmou depois |
| 10/09/1966 | 22526, capa e p. 8 | Morte em 17/08. Testemunha de Guarus fez "experiência científica" com os dois seis meses antes e viu "algo luminoso e de formato oval… soltando pelas extremidades uma faixa vermelha que parecia fogo". Idovan: "dificilmente conseguiremos desvendar…", "nossos recursos caíram por terra". Carlos Gein assume |
| 11/09/1966 | 22527, p. 11 | "Máscara de chumbo cega polícia" |
| 16/09/1966 | 22531, p. 9 | Inquérito sobre os exames que faltaram; Câmara de Campos vota pensão às famílias |
| 27/10/1966 | 22566, p. 11 | "Saída da polícia: caso das máscaras só o além resolve". Élcio "colaborava nas mesmas experiências"; os dois tomavam "drogas e cápsulas inventadas por eles mesmos para facilitar suas comunicações com o mundo dos espíritos", em "locais ermos", "depois de um ritual". Idovan crê em envenenamento acidental. Laudo: "causa mortis indeterminada devido ao adiantado estado de putrefação dos corpos" |
| 27/08/1967 | 22821, p. 14 | "Legistas revivem no RJ mistério da máscara de chumbo". Exumação no Cemitério do Caju, em Campos, pela equipe de Sebastião Faillace (IML do estado). Irmão José Pereira da Cruz: Manoel disse que ia fazer "sua última viagem" e depois diria "se realmente o espiritismo existe". Multidão e PM no cemitério |

## O que não está no jornal

- A palavra "seita": nenhuma ocorrência ligada ao caso nas 30 edições.
- O texto completo do bilhete, o arquivamento em 1969 e a confissão falsa de 1969 (Hamilton Bezani): só em relatos posteriores (Revista UFO, Wikipedia). Nas edições de maio de 1969 (23318 a 23346) não há nada sobre o caso.
- Divergências: o valor levado (2,3, 3 ou 4 milhões conforme a fonte) e a toxicologia (relatos posteriores dizem que não foi feita; o legista de 1966 fala em 2.000 reações negativas).

## Como achar uma frase na página (para a montagem)

`pdftotext -bbox -f <pág> -l <pág> edição.pdf saída.html` dá a caixa de cada palavra em pontos. Multiplicar por dpi/72 dá os pixels da página renderizada com `pdftoppm -r <dpi>`. O OCR é ruim em manchetes, então as caixas das manchetes foram conferidas olhando o recorte.
