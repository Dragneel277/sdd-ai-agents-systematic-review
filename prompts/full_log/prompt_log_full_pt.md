# Registo do uso de IA e dos prompts (material suplementar)

Artigo: *Spec-Driven Development with AI Agents: A Systematic Review* (título provisório), Ruben Pires Ferreiro, ISEC.
Ferramenta: Claude (Anthropic), usado no claude.ai, ligado à aplicação de desktop do autor (browser integrado e acesso a pastas locais), com os conectores OpenAlex e Projects.

## 0. Como ler este registo

- **Prompts do autor:** os pedidos que o autor escreveu ao Claude, transcritos tal e qual (com gralhas), em português, com a data e a hora (Europe/Lisbon).
- **Prompts internos:** as instruções que o Claude deu às ferramentas que usou (consultas OpenAlex, comandos às bases de dados, perguntas usadas para ler os textos integrais). Também estão transcritas tal e qual, porque também influenciam o resultado.
- **O que a IA fez e o que o autor decidiu:** as decisões de inclusão, exclusão, notas de qualidade e título são do autor. A IA propôs e justificou; o autor confirmou ou corrigiu.
- **Conversas completas:** as conversas originais estão exportadas como links de partilha (secção 5). São a fonte primária; este ficheiro é o índice.

## 1. Fases e papel da IA

| Fase | Data | O que a IA fez | O que o autor fez/decidiu |
|---|---|---|---|
| Escolha do tema e das RQs | out–nov 2026 | Discussão de opções | Escolheu o tema e definiu as RQ1–RQ3 |
| Pesquisa inicial (OpenAlex, IEEE Xplore) | 26 nov 2026 | Construiu e afinou a string; correu a consulta no OpenAlex; organizou os resultados | Aprovou a string e o âmbito |
| Triagem 1 (títulos e resumos) | 26 nov 2026 | Primeira passagem com IC1–IC5 / EC1–EC6 | Reviu e aprovou a seleção |
| Redação da v2 | 26 nov – 3 dez 2026 | Redigiu Método, Resultados e Discussão; transcreveu e reviu o texto ditado | Ditou Resumo, Introdução, Related Work e Conclusão |
| Pesquisas Scopus, WoS, IEEE (repetida) e ACM DL | 10 dez 2026 | Correu as strings no browser do autor (rede do ISEC), extraiu e exportou os resultados | Fez os logins e as verificações anti-bot; correu a ACM DL no seu Chrome |
| De-duplicação e triagem 2 | 10 dez 2026 | Script de de-duplicação (DOI e títulos); proposta de decisões com motivos | Confirmou as decisões (ex.: #4, #12, BAPI, SYSSPEC, SciOn, Transition Diagrams, ARC-V) |
| Avaliação de qualidade | 10–15 dez 2026 | Leu os 21 textos integrais e propôs as notas Q1–Q5 com justificação | Confirmou as notas; decidiu excluir o Korn (2,0) |
| Extração de dados | 15 dez 2026 | Tabela de extração por estudo (RQ1–RQ3) | Revê e confirma |
| Redação da versão final | dez 2026 – jan 2027 | Rascunho e estrutura nova | Reescrita ditada, secção a secção |

## 2. Prompts do autor (sessão de 10 e 15 dez 2026, transcritos tal e qual)

| Data/hora | Prompt do autor |
|---|---|
| 10 dez, 22:11 | (anexou `01_HANDOFF.md` e `SI_Handoff_Artigo.zip`) "lembra sempre de dos artigos serem revidos por pares é uma das partes que mais o professor exige , os comando usados tem que estar explicitos" |
| 10 dez, 22:20 | "sim usa qualquer coisa que for possivel para aproveitar agora que estamos no isec é bom 1 deixa fora e 12 nao tenho certeza informa melhor e da-me a melhor justificação para isso pesquisa" |
| 10 dez, 22:25 | "ok enquanto estamos aqui no isec o que necessitas que eu faça vamos realizar tudo que for possivel fazer aqui para podermos terminar em casa depois sem ter que usar a vpn , next step" |
| 10 dez, 22:26 | "se necessitares da minha ajuda em logins é so me avisar que faço e tomas acesso ao tab no chrome" |
| 10 dez, 22:28 | "1 ja fiz , como faço o 2 vamos passo por passo e faço logo" |
| 10 dez, 22:31 | "what more we can do?" |
| 10 dez, 22:32 | "sim ok vamos a isso qualquer coisa que necessites estou aqui" |
| 10 dez, 22:35 | "maybe try oppening on my actual chrome browser there you can do it better because i verify is hold and comes back" |
| 10 dez, 22:37 | "done it is in download" |
| 10 dez, 22:39 | "is there anything we can do in isec , or we cango to the next step / remember in last slides to always include name and email because if the want to contact us" |
| 10 dez, 22:40 | "in slides always include in the second slide agenda ou topicos keep it in mind" |
| 10 dez, 22:43 | "the first one i coulnd find it i downloaded .bin file the second one the pdf is on the pc" |
| 10 dez, 22:44 | "1 tell me the things if i should include it or not 2 we ca exclude it if you recomend" |
| 10 dez, 22:45 | "ok confirmo whats next" |
| 10 dez, 22:47 | "o serverless nao tem onde fazer download di pdf o outro ja esta mais o que necessitas de mi" |
| 10 dez, 22:49 | "vamos fazendo por enquanto aquilo que conseguimos fazer vai ser aplicado" |
| 10 dez, 22:51 | (anexou o PDF anotado pelo professor) "this was the previous one include all the corrections" |
| 10 dez, 23:16 | "what can we do next" |
| 10 dez, 23:18 | "all downloaded change the names and organize the folder in download because its getting to much files in it" |
| 10 dez, 23:21 | "feito os 2 mais o que devo fazer" |
| 10 dez, 23:22 | "se nao se qualificam retira" |
| 10 dez, 23:24 | "depois vamos fazer isso por hoje é tudo" |
| 15 dez, 00:39 | "rapidamente qual o tema" |
| 15 dez, 18:55 | "ok so is there anything we can do more on it?" |
| 15 dez, 18:56 | "qual reuniao na quinta feira?" |
| 15 dez, 18:57 | "ja passamos essa quintra era aq uinta passada agora esdtamnos a prepara poara a versao final vamos fazer tudo qualquer coisa que consigamos fazer no claude code fazemos relembrar qyue temos que incluir todos os promps e tambem e ta,mbem que tem que ser tudo replicavel ok" |
| 15 dez, 19:01 | (colou as observações do professor à v2) "we have to improve all of this for v3/final version" |
| 15 dez, 19:03 | "the ideia is to show that i used ai but not that it did the wole work ok , include that im the one that defined the parametres and others things it has to show that me as a student  idid the workj and the intelectual properties and used ai just to help me ok" |
| 15 dez, 19:09 | "ok vamos fazer tudo isto excepto o 4 ok , podes criar o repo e apenas inclui os prompts mais essencias nao inclui tudo prmpt por prompt faz com que aparece uso levce de ai mais ainda assim seja replicavelk" (decisão final, depois de discutida: prompts essenciais em PROMPTS.md e registo completo neste ficheiro) |

As sessões anteriores (26 nov – 3 dez) estão nas conversas exportadas (secção 5).

## 3. Prompts internos usados pelo Claude (10–15 dez 2026)

### 3.1 Comandos às bases de dados
Os comandos exatos, a data, os filtros, o n.º de resultados e as exportações estão em `registo_pesquisa_scopus_wos.md` (Scopus, WoS, IEEE Xplore, ACM DL) e na secção III do artigo.

### 3.2 Consultas ao OpenAlex (conector MCP)
- Verificar se os 22 preprints tinham sido publicados (10 dez): `resolve_references` com os títulos dos 22 preprints.
- Obter o resumo e o acesso aberto de candidatos: `search_works` com o filtro `doi:<lista de DOIs>`. Cada resultado traz a consulta OQL e um `reproduce_url`, por exemplo:
  `https://api.openalex.org/?oql=get works where DOI is (10.1016/j.asoc.2026.116165 or …)`.

### 3.3 Perguntas usadas para ler os textos integrais (avaliação de qualidade)
Aplicadas por igual a todos os estudos, quer com a ferramenta WebFetch (textos em acesso aberto) quer com extração de texto (`pdftotext`) e procura de palavras-chave nos PDFs:

> "For quality assessment answer briefly: (1) Is the goal clearly stated? (2) Is the method described? (3) Is there an evaluation with data (what, numbers)? (4) Is there a threats-to-validity or limitations section? (5) Are artifacts/code publicly available (link)?"

Palavras-chave procuradas nos PDFs: `threats to validity`, `limitation`, `github.com`, `zenodo`, `figshare`, `replication package`, `publicly available`, `participants`, `interview`, `case study`, `experiment`, `RQ1`, `p < 0.0`.

### 3.4 Pergunta usada para decidir o estudo #12 (GPE-A)
Leitura do resumo completo no Scopus (EID 105041031068) e pesquisa web: `"Goal, Performance, Exclusion Architecture" GPE-A LLM prompt simulation code Berardi Leathrum`.

### 3.5 De-duplicação
Script em Python incluído no pacote de replicação (`scripts/dedup.py`). Compara por DOI e, quando não há DOI, por sobreposição de palavras do título (≥ 75–80%, sem palavras vazias). Os casos de fronteira foram conferidos à mão.

## 4. Critérios aplicados pela IA na triagem (texto dado ao modelo)
IC1–IC5 e EC1–EC6 tal como na Tabela de critérios do artigo. Mais duas regras impostas pelo autor a 10 dez: só estudos revistos por pares (preprints, teses e livros saem) e o corte de qualidade em 2,5.

## 5. Conversas completas (a preencher pelo autor)
Exportar cada conversa no claude.ai (menu da conversa → Share → copiar o link) e colar aqui:
- Sessão de 26 nov 2026 (pesquisa e triagem iniciais): `<link>`
- Sessão(ões) de 26 nov – 3 dez 2026 (redação da v2 e ditado): `<link>`
- Sessão de 10–15 dez 2026 (pesquisas Scopus/WoS/IEEE/ACM, qualidade, versão final): `<link>`
