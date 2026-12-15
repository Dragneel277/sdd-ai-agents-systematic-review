# Use of AI and essential prompts

**Author:** Ruben Pires Ferreiro (ISEC). **AI assistant:** Claude (Anthropic), used as a supporting tool under the author's direction.

This file lists the essential prompts, those that determined how the review was carried out. The **complete log** (every prompt transcribed verbatim with date and time, and links to the exported conversations) is in [`prompts/full_log/`](prompts/full_log/).

## 1. Division of work

| Phase | Author (decisions) | AI assistant (support) |
|---|---|---|
| Topic, research questions and scope (PICOC) | Chose the topic, wrote RQ1–RQ3, defined the scope | Discussed options when asked |
| Criteria and quality questions | Approved IC/EC and the 2.5 threshold; imposed the peer-review rule | Proposed wording; formatted tables |
| Searches | Approved the databases; signed in with institutional access; ran the ACM DL search | Executed and exported the other queries |
| Screening | Decided every inclusion and exclusion | De-duplication script; proposed decisions with reasons |
| Quality assessment and extraction | Confirmed or corrected every score; excluded one study | Read the full texts; proposed scores and extraction |
| Writing | Dictated the abstract, introduction, related work and conclusion; rewrote and approved the text | Drafted other parts from the author's decisions; edited language |

## 2. Essential prompts of the author (original in Portuguese, with English translation)

| Date | Prompt (original) | Translation | Effect on the review |
|---|---|---|---|
| 10 Dec 2026 | "lembra sempre de dos artigos serem revidos por pares é uma das partes que mais o professor exige, os comando usados tem que estar explicitos" | "always remember that the articles must be peer-reviewed, this is what the professor requires most; the commands used must be explicit" | Peer review became an inclusion criterion (IC4) and every search command is reported exactly |
| 10 Dec 2026 | "usa qualquer coisa que for possivel para aproveitar agora que estamos no isec … 1 deixa fora e 12 nao tenho certeza informa melhor e da-me a melhor justificação" | "use whatever is possible while we are at ISEC … leave #1 out; I am not sure about #12, inform me better and give me the best justification" | Scopus, WoS, IEEE Xplore and ACM DL searched with institutional access; borderline studies decided by the author |
| 10 Dec 2026 | "1 tell me the things if i should include it or not 2 we can exclude it if you recommend" / "ok confirmo" | — | Author's confirmation of the borderline inclusion and exclusion decisions |
| 10 Dec 2026 | "se nao se qualificam retira" | "if they do not qualify, remove them" | Studies below the quality threshold (2.5) excluded |
| 10 Dec 2026 | (annotated v2 attached) "include all the corrections" | — | The professor's review comments were applied to the paper |
| 15 Dec 2026 | "temos que incluir todos os prompts e … tem que ser tudo replicável" | "we must include all prompts and … everything must be replicable" | This repository |

Prompts from the earlier sessions (26 Nov to 3 Dec 2026: topic, search string, first screening and dictation of the v2 text) are in the exported conversations linked in the full log.

## 3. Essential instructions given by the assistant to tools

- **Database queries:** exactly the commands in [`search/SEARCH_COMMANDS.md`](search/SEARCH_COMMANDS.md).
- **Screening:** the criteria IC1–IC5 and EC1–EC6 of the paper (Table III), applied to title, then abstract, then full text.
- **Quality assessment:** the same questions, applied to every full text:
  > "For quality assessment answer briefly: (1) Is the goal clearly stated? (2) Is the method described? (3) Is there an evaluation with data (what, numbers)? (4) Is there a threats-to-validity or limitations section? (5) Are artifacts/code publicly available (link)?"
- **Data extraction:** for each study, the specification format and workflow (RQ1), the quantitative results (RQ2) and the challenges (RQ3), as in [`extraction/data_extraction_20.csv`](extraction/data_extraction_20.csv).
