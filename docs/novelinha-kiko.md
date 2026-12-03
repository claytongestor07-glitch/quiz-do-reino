# As Aventuras do Kiko — novelinha exclusiva do TikTok (9:16)

**Regra do senhor (2026-12-03):** todo roteiro do TikTok é diferente do YouTube. O YouTube continua com o quiz como está; o TikTok
recebe só conteúdo próprio (a novelinha), com roteiro inédito em cada capítulo, sem repetir falas, mistérios ou animais
entre capítulos e sem reaproveitar cortes do YouTube.

Série curta e contínua, feita só para o TikTok, com capítulos de 60 a 90 s. Cada capítulo termina com um gancho para o próximo, como uma novelinha.
O mesmo Kiko do Quiz do Reino: raposinha detetive de coroa, colete azul, lenço azul e lupa, com a voz clonada da vinheta.

## Premissa
O Kiko é o pequeno detetive do Reino Animal. Todo dia chega um "mistério" no Mural do Reino: um bicho desaparecido, um barulho
estranho, um presente sem dono. Com a lupa e a ajuda dos amigos, ele segue as pistas e descobre um animal novo, sempre com
uma curiosidade verdadeira sobre ele. A novela leva o público ao quiz, e o quiz leva à novela.

## Personagens fixos
- **Kiko** (raposa, protagonista): curioso, corajoso, às vezes apressado; bordão "Pista encontrada!".
- **Dona Coruja Sábia**: guarda o Mural do Reino e dá a dica final.
- **Tito, o tatu**: melhor amigo, medroso e engraçado, vira bolinha quando se assusta.
- Animais convidados: um por capítulo, sempre do catálogo do quiz (ariranha, quokka, urutau...).

## Formato de cada capítulo (9:16)
| Tempo | O que acontece |
|---|---|
| 0–3 s | Gancho: o mistério aparece ("Sumiu o ovo do Mural do Reino!") |
| 3–15 s | Kiko e Tito aceitam o caso |
| 15–45 s | Três pistas, cada uma com a lupa do Kiko (pausa para a criança tentar adivinhar) |
| 45–65 s | Revelação do animal e a curiosidade verdadeira |
| 65–80 s | Gancho do próximo capítulo + "Siga para ver o próximo mistério!" |

## Primeiros capítulos
1. **O Ovo Misterioso**: um ovo enorme aparece no Mural. De quem é? (ema)
2. **O Barulho da Meia-Noite**: alguém grita na floresta toda noite. (bugio)
3. **O Galho que Piscou**: um galho seco abre os olhos! (urutau)
4. **A Casa de Barro**: alguém construiu um forninho no alto do poste. (joão-de-barro)
5. **O Sorriso na Ilha**: um bichinho que vive sorrindo pede ajuda. (quokka)

## Capítulo 1 — O Ovo Misterioso (roteiro)
- **Kiko** (assustado, apontando): "Gente! Tem um ovo GIGANTE no Mural do Reino!"
- **Tito**: "Ai, ai… e se for de um dinossauro?" (vira bolinha)
- **Kiko** (lupa no olho): "Detetive Kiko no caso! Pista número um: o ovo é verde-escuro e enorme!"
- **Kiko**: "Pista dois: pegadas de três dedos… e muito grandes!"
- **Kiko**: "Pista três: penas cinzentas… mas esse bicho não voa!"
- **Kiko** (para a câmera): "Você já sabe de quem é? Fala aí!" (2 s de pausa)
- **Dona Coruja**: "Muito bem, Kiko. Esse ovo é da ema, a maior ave do Brasil!"
- **Kiko**: "E quem choca os ovos da ema é o papai! Pista encontrada!"
- **Tito**: "Kiko… ouviu isso? Tem alguém gritando na floresta…"
- **Kiko** (para a câmera): "Esse mistério fica para amanhã! Siga para não perder!"

Fato conferido: na ema, o macho choca e cuida dos ovos.

## Produção
- Mesmo motor das histórias do Kenji (`KenjiStudio/scripts/pipeline.py`): quadros-chave → animação Wan 2.2 → voz Chatterbox
  com o timbre do Kiko → sincronia labial LatentSync → montagem. Precisa da opção 9:16 (480x832).
- Antes de produzir capítulos inteiros, um teste de 5 a 10 s vai para aprovação do senhor (regra do canal).
- GPU: o Kaggle gratuito dá 2 sessões ao mesmo tempo e ~30 h por semana, já divididas com o Kenji e o quiz.
