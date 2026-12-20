---
name: edicao-dinamica-depth-ui
description: Padrão de edição dinâmica do Clayton para TODAS as novas criações em vídeo (Reels, Shorts, anúncios, Quiz do Reino, Aqua Fôlego, AIWA e outros clientes). Use sempre que for criar ou editar um vídeo novo, salvo se o pedido disser outro estilo. Estilo "depth UI": fundo escuro, painéis de interface em perspectiva 3D, tipografia cinética palavra por palavra com palavra-chave em destaque neon, mascote reagindo, câmera sempre em movimento e sem cortes secos.
---

# Edição dinâmica "depth UI" (referência oficial)

Referência enviada pelo Clayton em 20/12/2026 (reel vertical de 46 s, 576×1024, 30 fps, -14 LUFS).
Quadros de referência em `referencia/`:
- `folha-por-segundo.jpg`: 1 quadro por segundo do vídeo inteiro (estrutura e ritmo).
- `ritmo-palavra-a-palavra.jpg`: 2 s a 6 fps mostrando como o texto entra palavra a palavra.
- `detalhes-tipografia-ui.jpg`: título, painel de terminal e contador em tamanho real.

## A regra principal: nada fica parado
- **Um beat visual novo a cada 0,5 a 1,5 s**: entra uma palavra, um painel acende, um número sobe, a câmera gira um pouco, o mascote reage.
- **Sem cortes secos.** A referência tem praticamente 1 corte em 46 s. As cenas se transformam umas nas outras: a câmera atravessa ou dá zoom num painel, que vira a próxima cena; os elementos se reorganizam; há flashes de luz neon e passagens por desfoque.
- **A câmera está sempre se movendo**: aproximação lenta, leve rotação 3D (tilt de 5 a 15°), parallax entre camadas (fundo, painéis, texto, mascote).

## Visual
- **Fundo**: quase preto (#0b0d0a a #121410), com brilho radial suave da cor de destaque no topo, como uma luz de estúdio. Leve vinheta.
- **Uma cor de destaque neon**, usada com moderação: na referência é verde-limão (#c8f031 aprox.), com brilho (glow) nos títulos e nos itens ativos. Todo o resto fica em cinza/branco.
- **Painéis de UI**: cartões escuros com borda fina, cantos arredondados de 8 a 14 px, rótulos pequenos em fonte mono, mostrados em perspectiva 3D. Exemplos: linha do tempo de edição, medidor de áudio, terminal, lista numerada, contador. Os painéis ilustram a fala: não são enfeite.
- **Estados com cor**: vermelho para o "antes/erro" (CLIPPING, NO MATCH), neon para o "depois/certo" (ON BEAT, EXACT, IN RANGE). Selos tipo pílula ("FREE", "ON BEAT") aparecem com um pequeno "pop" de escala.

## Tipografia
- **Títulos**: sans geométrica pesada em caixa alta (Inter Display Black/ExtraBold ou Montserrat Black), com espaçamento apertado. A palavra-chave fica em neon com glow e o resto em branco/cinza. Exemplo: "FIX CLAUDE'S" em branco e "SOUND EFFECTS" em neon.
- **Hierarquia por tamanho dentro da frase**: palavra pequena antes e palavra grande depois, como "RIGHT **PLACE.** / RIGHT **LEVEL.**".
- **Entrada palavra por palavra**, sincronizada com a narração: cada palavra entra com fade e desfoque saindo (blur, depois nitidez) em 4 a 6 frames. O título se monta em 2 a 3 beats.
- **Legenda viva no centro**: uma palavra por vez, em uma pílula escura pequena, trocando no ritmo da fala.
- **Números contam**: contadores rolam até o valor (4.562.283 → 5.000.000+), em fonte mono ou tabular.

## Mascote
- Um mascote pequeno da marca fica sempre em cena (canto inferior), reagindo a cada beat: pulinho, braços para cima, olhar para o painel, segurar um objeto. Ele dá personalidade e continuidade entre as cenas.
- Por marca: Quiz do Reino = raposa Kiko. Aqua Fôlego = mascote da Aqua (pedir o arquivo se não estiver no projeto). Clientes sem mascote = ícone ou logo animado da marca.

## Estrutura de roteiro (reels de 30 a 50 s)
1. **Gancho, 0 a 3 s**: título grande com a palavra-chave em neon e uma prévia do resultado já em movimento.
2. **Problema, 3 a 8 s**: painel mostrando o "antes" em vermelho e o erro.
3. **Lista numerada, 01/02/03**: cada item ganha uma "cena-painel" com uma demonstração rápida, com cadeado abrindo, barra de progresso "UNLOCKED 1/3" e selo.
4. **Prova ou escala**: contador grande, mosaico de cartões ou antes/depois.
5. **CTA final**: "COMENTE "PALAVRA"" com a palavra em neon. A caixa de comentário digita sozinha, o botão de enviar pulsa e aparece "aqui está o link".

## Som
- Narração clara masculina ou feminina, ritmo rápido, sem pausas longas.
- Efeito sonoro em TODO beat visual: whoosh na transição, pop/clique no selo, tick no contador, riser antes da revelação. Trilha baixa por baixo.
- Master em -14 LUFS (o mesmo da referência).
- Para TV indoor sem som: manter o mesmo ritmo visual, sem depender da narração. A legenda central passa a carregar a mensagem.

## Adaptação por marca (trocar só a cor de destaque e o mascote)
| Marca | Fundo | Destaque neon | Mascote |
|---|---|---|---|
| Padrão / referência | quase preto | verde-limão #c8f031 | — |
| Aqua Fôlego | azul-marinho bem escuro #04122e | ciano #3fd3ff | mascote Aqua |
| AIWA Growth | preto #0d0b12 | lilás/roxo #b48cff | logo AIWA |
| Quiz do Reino | conforme `src/tema.ts` | cor de destaque do tema | Kiko |

Em material com filmagem real (ex.: escola de natação), a filmagem entra DENTRO dos painéis/cartões em perspectiva, ou em tela cheia com os painéis de UI flutuando por cima. O ritmo continua o mesmo.

## Como produzir
- **Ferramenta preferida: Remotion** (React), com `interpolate`/`spring` para cada beat, `perspective` + `rotateX/rotateY` em CSS para o 3D, `filter: blur()` para as entradas e `textShadow` para o glow.
- Planejar uma **tabela de beats** (tempo → elemento → efeito sonoro) antes de animar, ancorada nas palavras da narração.
- Render 30 fps. Vertical 1080×1920 para Reels/Shorts. Horizontal 1920×1080 só para TV/YouTube.
- Sem preços ou promoções inventadas. Números de demonstração precisam parecer demonstração, salvo dado real do cliente.
- Conferir quadros (contact sheet) antes de entregar: legibilidade, nada cortado nas bordas, destaque usado com moderação.
