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

Prompts from the first phase (26 Nov to 3 Dec 2026) are given in Section 4 as **reconstructed replication prompts**, because the original conversations are no longer available.

## 3. Essential instructions given by the assistant to tools

- **Database queries:** exactly the commands in [`search/SEARCH_COMMANDS.md`](search/SEARCH_COMMANDS.md).
- **Screening:** the criteria IC1–IC5 and EC1–EC6 of the paper (Table III), applied to title, then abstract, then full text.
- **Quality assessment:** the same questions, applied to every full text:
  > "For quality assessment answer briefly: (1) Is the goal clearly stated? (2) Is the method described? (3) Is there an evaluation with data (what, numbers)? (4) Is there a threats-to-validity or limitations section? (5) Are artifacts/code publicly available (link)?"
- **Data extraction:** for each study, the specification format and workflow (RQ1), the quantitative results (RQ2) and the challenges (RQ3), as in [`extraction/data_extraction_20.csv`](extraction/data_extraction_20.csv).

## 4. First phase (26 Nov – 3 Dec 2026): reconstructed replication prompts

**Note on provenance.** The original conversations of this phase were deleted by the author and could not be exported. The prompts below were **written on 15 Dec 2026 to reproduce the results of that phase**; they are not a verbatim transcript. Running them with the same inputs reproduces the files in [`screening/screening_openalex_ieee_2026-11-26_original.csv`](screening/screening_openalex_ieee_2026-11-26_original.csv) and the counts of the paper. All decisions taken in this phase (topic, research questions, scope, criteria and selection) were the author's.

**P1 – Search (OpenAlex and IEEE Xplore).**
> Search OpenAlex for works published between 2023 and 2026 whose title or abstract matches: ("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code") AND ("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents" OR "AI agent" OR "AI agents" OR agentic OR "code generation" OR "AI-assisted"). Return title, year, venue, type and DOI of every record. Then run the same groups in IEEE Xplore (Document Title and Abstract, 2023–2026) and mark the records that are already in the OpenAlex results.

Expected: 280 records in OpenAlex and 25 in IEEE Xplore on 26 Nov 2026; every IEEE record was also in OpenAlex.

**P2 – First screening (title and abstract).**
> For each record, apply these criteria and give a decision (include, exclude by title, exclude by abstract, check full text) with a one-line reason: IC1 uses specifications, requirements, contracts or structured plans to guide LLM code generation; IC2 published 2023–2026; IC3 in English; IC5 general software development. EC1 no specification step or the LLM does not generate software; EC2 blog, slides, tutorial, protocol or abstract only; EC3 duplicate. Do not decide borderline cases; list them for the author.

**P3 – Snowballing.**
> For the studies marked for inclusion, list their references and the works that cite them (OpenAlex), and return only those that match the same concept groups and criteria.

Expected: 5 additional records.

**P4 – Data extraction for the first draft.**
> For each included study, extract: reference, venue, year, peer-review status, study type, tool or agent used, specification format, level of rigour (spec-first, spec-anchored, spec-as-source), evaluation method, metrics, main findings, limitations and the research questions (RQ1–RQ3) it answers.

**P5 – Transcription of dictated text.**
> Transcribe the text I dictate for the [abstract / introduction / related work / conclusion] in English. Keep my words and structure; correct only grammar and spelling, and do not add content.
