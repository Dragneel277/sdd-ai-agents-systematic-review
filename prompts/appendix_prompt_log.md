# Appendix: prompt log

**Scope.** This log lists the author's prompts that conducted the review (search, screening, assessment, extraction and writing), including short operational messages, transcribed verbatim (Portuguese or English as written) with date and time (Europe/Lisbon). Prompts already quoted in [`PROMPTS.md`](../PROMPTS.md) are marked there as P1–P8. Messages about other course deliverables (presentation slides) and about how to format this log and the AI-use statement are outside this scope and are not listed. The conversations of 26 Nov – 3 Dec 2026 were not preserved (see the reconstructed prompts R1–R5 in `PROMPTS.md`).

| Date and time | Prompt | Context |
|---|---|---|
| 10 Dec, 22:11 | "lembra sempre de dos artigos serem revidos por pares é uma das partes que mais o professor exige , os comando usados tem que estar explicitos" | P1 |
| 10 Dec, 22:20 | "sim usa qualquer coisa que for possivel para aproveitar agora que estamos no isec é bom 1 deixa fora e 12 nao tenho certeza informa melhor e da-me a melhor justificação para isso pesquisa" | P2 |
| 10 Dec, 22:25 | "ok enquanto estamos aqui no isec o que necessitas que eu faça vamos realizar tudo que for possivel fazer aqui para podermos terminar em casa depois sem ter que usar a vpn , next step" | Searches with institutional access |
| 10 Dec, 22:26 | "se necessitares da minha ajuda em logins é so me avisar que faço e tomas acesso ao tab no chrome" | Database sign-in |
| 10 Dec, 22:28 | "1 ja fiz , como faço o 2 vamos passo por passo e faço logo" | Scopus export |
| 10 Dec, 22:31 | "what more we can do?" | — |
| 10 Dec, 22:32 | "sim ok vamos a isso qualquer coisa que necessites estou aqui" | IEEE Xplore and ACM DL searches |
| 10 Dec, 22:35 | "maybe try oppening on my actual chrome browser there you can do it better because i verify is hold and comes back" | ACM DL search run by the author |
| 10 Dec, 22:37 | "done it is in download" | ACM DL export |
| 10 Dec, 22:43 | "the first one i coulnd find it i downloaded .bin file the second one the pdf is on the pc" | Full-text retrieval |
| 10 Dec, 22:44 | "1 tell me the things if i should include it or not 2 we ca exclude it if you recomend" | P3 |
| 10 Dec, 22:45 | "ok confirmo whats next" | P4 |
| 10 Dec, 22:47 | "o serverless nao tem onde fazer download di pdf o outro ja esta mais o que necessitas de mi" | Full text not retrieved |
| 10 Dec, 22:49 | "vamos fazendo por enquanto aquilo que conseguimos fazer vai ser aplicado" | — |
| 10 Dec, 22:51 | (annotated v2 attached) "this was the previous one include all the corrections" | P6 |
| 10 Dec, 23:16 | "what can we do next" | Quality assessment |
| 10 Dec, 23:18 | "all downloaded change the names and organize the folder in download because its getting to much files in it" | File organisation |
| 10 Dec, 23:21 | "feito os 2 mais o que devo fazer" | Full-text retrieval |
| 10 Dec, 23:22 | "se nao se qualificam retira" | P5 |
| 10 Dec, 23:24 | "depois vamos fazer isso por hoje é tudo" | — |
| 15 Dec, 00:39 | "rapidamente qual o tema" | — |
| 15 Dec, 18:55 | "ok so is there anything we can do more on it?" | — |
| 15 Dec, 18:56 | "qual reuniao na quinta feira?" | — |
| 15 Dec, 18:57 | "ja passamos essa quintra era aq uinta passada agora esdtamnos a prepara poara a versao final vamos fazer tudo qualquer coisa que consigamos fazer no claude code fazemos relembrar qyue temos que incluir todos os promps e tambem e ta,mbem que tem que ser tudo replicavel ok" | P7 |
| 15 Dec, 19:01 | (the professor's comments pasted) "we have to improve all of this for v3/final version" | P8 |
| 15 Dec, 19:13 | "vamos fazer usando o claude code" | Creation of this repository |

## Internal prompts of the AI assistant
- Database commands: [`search/SEARCH_COMMANDS.md`](../search/SEARCH_COMMANDS.md).
- OpenAlex verification of preprints (10 Dec): `resolve_references` with the titles of the 22 preprints of the first draft; none had been published.
- Retrieval of abstracts and open-access links: OpenAlex `search_works` with a `doi:` filter; each result returns a reproducible OQL query.
- Quality assessment: question I1 in `PROMPTS.md`, applied to every full text, together with a keyword search of the PDFs (`threats to validity`, `limitation`, `github.com`, `zenodo`, `replication package`, `participants`, `case study`, `experiment`, `p < 0.0`).
- De-duplication: [`scripts/dedup.py`](../scripts/dedup.py).
