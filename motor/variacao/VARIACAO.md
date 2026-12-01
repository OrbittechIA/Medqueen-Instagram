# Motor de variação do @medqueen.ia (desde 01/12/2026)

Por que existe: em 01/12/2026 o Matheus reclamou que o feed estava "tudo igual". Diagnóstico: quase todo carrossel saía com a mesma capa do Best Content (título com palavra grifada + 3 cards com ícone + "ARRASTE"), o mesmo gancho ("X: o que cai na prova") e o mesmo pilar (estudo). A partir da semana de 07/12, toda pauta passa por este arquivo e pelo `checar_variacao.py` antes de gerar qualquer arte.

Regra de ouro: a variação é decidida NA PAUTA, não no Best Content. O prompt de cada arte diz exatamente qual layout usar (texto do catálogo abaixo). Sem isso o Best Content volta pro layout padrão dele.

## 1. Pilares e cota semanal (7 feeds)
| Pilar | Cota | O que é |
|---|---|---|
| VENDA | 3 (os 2 motions + 1 carrossel) | Produto e oferta: o que a MedQueen IA faz, objeção, preço, 7 dias grátis. Sempre puxando pra IA feita pra Medicina. |
| ESTUDO | 2 | Conteúdo de nível alto (caso clínico com raciocínio, questão estilo residência com o porquê das erradas, erro comum, diretriz que mudou, interpretação de exame). |
| CALENDARIO | 1 | O que está acontecendo agora: prova de residência da semana, resultado de ENAMED/ENARE, edital, notícia de saúde com fonte oficial, novidade de IA na medicina. |
| MARCA | 1 | Humor/meme do estudante, bastidor, comunidade, a Queen com expressão. Leve, compartilhável. |

Reel de questão (qui 12:30) conta à parte, é ESTUDO.

## 2. Catálogo de layouts (o que vai escrito no prompt do Best Content)
Cada layout tem um texto pronto pra colar no pedido, depois do conteúdo. Fundo sempre claro (gradiente lilás claro para creme), sem fundo escuro, sem pessoa gerada por IA.

| Cód | Nome | Texto pro prompt (colar no pedido) | Bom pra |
|---|---|---|---|
| L01 | Título + 3 cards | "Capa: título grande com uma palavra grifada e 3 cartões com ícone embaixo." | Lista de 3 itens. **No máximo 1 vez por semana.** |
| L02 | Ficha do paciente | "Capa em formato de ficha de prontuário: cabeçalho 'Paciente', idade, queixa e 2 sinais vitais em destaque, e a pergunta grande embaixo. Sem 3 cartões com ícone." | Caso clínico |
| L03 | Questão de prova | "Capa em formato de questão de prova: selo da banca no topo, enunciado curto, 4 alternativas em caixas, sem marcar a correta. Sem 3 cartões com ícone." | Quiz, questão comentada |
| L04 | Lado a lado | "Capa dividida ao meio na vertical, coluna A e coluna B com cores diferentes e um 'x' grande no meio." | Diferencial A x B |
| L05 | Número gigante | "Capa com um número enorme ocupando metade da arte e uma frase curta explicando o número." | Dado, dose, prazo |
| L06 | Conversa com a Queen | "Capa com um celular de frente mostrando balões de conversa: pergunta do aluno à direita, resposta da Queen IA à esquerda." (tela do HyperFrames anexada) | Produto, dúvida real |
| L07 | Meme do estudante | "Capa estilo post de rede social: frase curta em primeira pessoa no topo, tipo 'eu saindo da prova:', e a Queen IA com a expressão anexada embaixo." (pose 08, 19, 29, 30, 48, 49 ou 50) | Humor, MARCA |
| L08 | Checklist | "Capa em formato de folha de caderno com 4 caixinhas de checklist, duas marcadas." | Véspera, rotina |
| L09 | Fluxograma | "Capa com um fluxograma simples de 3 caixas ligadas por setas, de cima pra baixo." | Conduta, algoritmo |
| L10 | Calendário | "Capa com um calendário do mês com 3 ou 4 datas circuladas e o nome da prova em cada uma." | Provas da semana |
| L11 | Mito ou verdade | "Capa com a frase entre aspas e um carimbo grande 'MITO' ou 'VERDADE' inclinado por cima." | Crença comum |
| L12 | Erro x certo | "Capa com duas linhas: a errada riscada com X vermelho e a certa com check verde, letras grandes." | Erro que todo mundo comete |
| L13 | Manchete | "Capa em formato de manchete de jornal: selo 'NOTÍCIA', título em 2 linhas, data e nome da fonte oficial embaixo." | Notícia com fonte |
| L14 | Produto no aparelho | "Capa com o aparelho anexado (tela do app) grande no centro e uma frase curta em cima. Não desenhar outra tela." | VENDA |
| L15 | Antes x depois | "Capa dividida na horizontal: em cima 'sem IA' com tons acinzentados e bagunça de papéis; embaixo 'com a MedQueen IA' limpo e organizado." | VENDA |
| L16 | Só tipografia | "Capa só com tipografia: uma pergunta ou frase forte em letras enormes, sem ícone, sem ilustração." | Opinião, provocação |

Slides do meio também variam: não repetir o mesmo desenho de slide (ex.: 3 cartões com ícone) em todos. Pedir "cada slide com composição diferente: um com número grande, um com lista, um com destaque em caixa".

## 3. Ganchos (tipo da primeira frase da capa)
PERGUNTA ("Você interna ou manda pra casa?"), NUMERO ("30 mL/kg e não 2 litros"), ERRO ("O erro que derruba na prova de GO"), CONTRASTE ("Parece asma, é DPOC"), DATA ("Domingo tem SUS-SP"), POV ("Eu na véspera da prova:"), SEGREDO ("O que a banca não fala no enunciado"), DESAFIO ("Acerta essa em 10 segundos?"), PROVOCACAO ("Estudar mais não é o problema").
Regra: o mesmo tipo de gancho no máximo 2 vezes na semana e nunca em dois feeds seguidos. "X: o que cai na prova" está gasto: usar no máximo 1 vez por mês.

## 4. Séries fixas (dão identidade sem ficar igual)
- **A prova cobrou**: tema que caiu numa prova de residência recente, reescrito com as nossas palavras (nunca copiar o enunciado da banca), e o porquê de cada alternativa.
- **Pegadinha de prova #N**: já existe (#2 saiu); continuar numerando.
- **Plantão em 3 linhas**: caso relâmpago, 3 linhas de paciente e a conduta.
- **Queen responde**: dúvida real achada no Reddit ou em comentário de cursinho, respondida pela Queen (layout L06).
- **Contagem pra prova**: calendário das provas da semana (layout L10), sempre perto de prova grande.
Cada série aparece no máximo 1 vez por semana.

## 5. VENDA sem cara de anúncio chato (banco de ângulos)
Fatos do produto a usar (conferir no `medqueen-gateway-pagamento` do projeto se mudou): 7 dias grátis, depois R$ 29,90 por mês, cancela quando quiser (desde 30/11/2026).
1. **Preço por dia**: "R$ 29,90 por mês dá menos de R$ 1 por dia" (29,90 / 30 = 0,997, conta conferida).
2. **Seu material vira questão**: PDF da aula vira resumo, flashcards e simulado (L14 ou L06).
3. **IA feita pra Medicina x IA generalista**: a generalista responde qualquer coisa; a Queen estuda o SEU material e cobra do jeito da prova. Nunca citar ChatGPT/Gemini pelo nome nem ensinar prompt pra elas.
4. **Objeção "IA erra"**: a Queen responde a partir do material que você mandou e mostra de onde tirou (só se o app fizer isso na tela usada; conferir no HyperFrames).
5. **Antes x depois da semana de prova** (L15).
6. **7 dias pra testar**: o que dá pra fazer nos 7 dias grátis (roteiro dia a dia com funções reais do app).
Proibido: depoimento, avaliação, número de alunos ou resultado inventado; nome de concorrente; promessa de aprovação.

## 6. Stories (3 por dia): tipos e rodízio
Tipos: S1 quiz de caso (resposta no dia seguinte), S2 resposta do quiz, S3 dica da Queen (com a Queen, slot das 15:50), S4 isso ou aquilo (2 opções lado a lado), S5 contagem pra prova, S6 tela do produto no aparelho (HyperFrames), S7 chamada pro post do feed do dia ("hoje às 18:50 no feed"), S8 notícia/data em 1 frase, S9 meme/POV com a Queen.
Regras: no mesmo dia, 3 tipos diferentes; nenhum tipo mais de 4 vezes na semana; S6 pelo menos 2 vezes na semana; quiz (S1) sempre seguido da resposta (S2) no dia seguinte.

## 7. Regras gerais que o checador cobra
- Dois feeds seguidos nunca com o mesmo layout; layout no máximo 2 vezes na semana (L01 no máximo 1).
- Cota de pilar da seção 1.
- Tema não pode repetir o de nenhum post dos últimos 28 dias (`registro.csv`).
- Queen em 3 ou 4 feeds, nunca 3 dias seguidos, pose diferente em cada.
- **Sem CTA de comentário** ("comenta aqui", "comente X") enquanto a base for de seguidores comprados (regra do Matheus, 25/10/2026). CTA fixo: "Aproveite os 7 dias de teste grátis. Link na bio."

## 8. Fluxo na rotina de segunda
1. Pesquisa da seção "NÍVEL DO CONTEÚDO" do LEIA-ME (Reddit e afins) + calendário de provas da semana (Sanar e Medway mantêm a lista; conferir no edital) + notícia de saúde com fonte oficial.
2. Montar `motor/posts/semana_AAAA_MM_DD.csv` (colunas iguais ao modelo de 07/12) escolhendo pilar, layout, gancho, série e pose.
3. `python3 motor/variacao/checar_variacao.py motor/posts/semana_AAAA_MM_DD.csv` até sair "OK".
4. Gerar no Best Content com o texto do layout no prompt; conferir que a capa saiu no layout pedido (se veio o L01 sem ser pedido, corrigir no chat do editor ou refazer a capa).
5. Depois de agendar, acrescentar as linhas da semana em `registro.csv`.
