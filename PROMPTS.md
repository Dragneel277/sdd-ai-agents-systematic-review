# Use of AI in this review

**Author:** Ruben Pires Ferreiro (ISEC). **AI assistant:** Claude (Anthropic), used as a supporting tool under the author's direction.

This file explains, phase by phase, how the review was carried out, what the author decided and how the AI assistant supported each step, with the essential prompts that shaped the method and the decisions. The other prompts used to conduct the review are listed in [Appendix: prompt log](prompts/appendix_prompt_log.md).

## Phase 1 – Topic and research questions
The author chose the topic (spec-driven development with AI coding agents), wrote the research questions RQ1–RQ3 and defined the scope (PICOC). The AI assistant was used only to discuss options when asked.

## Phase 2 – Gathering the studies
The author asked the AI assistant to gather all studies that could relate to the topic, using a search string with two concept groups (specification terms and LLM-coding terms).

> **R1 (reconstructed¹)** – Search OpenAlex for works published between 2023 and 2026 whose title or abstract matches: ("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code") AND ("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents" OR "AI agent" OR "AI agents" OR agentic OR "code generation" OR "AI-assisted"). Return title, year, venue, type and DOI of every record. Then run the same groups in IEEE Xplore (Document Title and Abstract, 2023–2026) and mark the records already found in OpenAlex.
> *Result: 280 records (OpenAlex) and 25 (IEEE Xplore) on 26 Nov 2026.*

> **R3 (reconstructed¹)** – For the studies marked for inclusion, list their references and the works that cite them (OpenAlex), and return only those that match the same concept groups and criteria.
> *Result: 5 additional records.*

After the first draft, the author required that only peer-reviewed studies count and that every search be reported with its exact command, and extended the search to more databases using his institutional access:

> **P1 (10 Dec 2026, verbatim)** – "lembra sempre de dos artigos serem revidos por pares é uma das partes que mais o professor exige, os comando usados tem que estar explicitos"
> *(always remember that the articles must be peer-reviewed, which the professor requires most; the commands used must be explicit)*

> **P2 (10 Dec 2026, verbatim)** – "usa qualquer coisa que for possivel para aproveitar agora que estamos no isec … 1 deixa fora e 12 nao tenho certeza informa melhor e da-me a melhor justificação para isso"
> *(use whatever is possible while we are at ISEC … leave #4 out; I am not sure about #12, inform me better and give me the best justification)*

> **I2 (instruction to the databases)** – the exact commands in [`search/SEARCH_COMMANDS.md`](search/SEARCH_COMMANDS.md) for Scopus, Web of Science, IEEE Xplore and ACM DL.
> *Result on 10 Dec 2026: Scopus 82, WoS 44, IEEE Xplore 35, ACM DL 32.*

## Phase 3 – Screening against the guidelines
Records that did not follow the inclusion and exclusion criteria defined by the author were removed: first by title, then by abstract.

> **R2 (reconstructed¹)** – For each record, apply these criteria and give a decision (include, exclude by title, exclude by abstract, check full text) with a one-line reason: IC1 uses specifications, requirements, contracts or structured plans to guide LLM code generation; IC2 published 2023–2026; IC3 in English; IC5 general software development. EC1 no specification step or the LLM does not generate software; EC2 blog, slides, tutorial, protocol or abstract only; EC3 duplicate. Do not decide borderline cases; list them for the author.

## Phase 4 – Full-text assessment and the author's decisions
The full texts of the remaining studies were assessed. The AI assistant read them and proposed, for each one, a quality score with a written justification; the author reviewed every proposal and decided which studies to keep.

> **I1 (question applied to every full text)** – "For quality assessment answer briefly: (1) Is the goal clearly stated? (2) Is the method described? (3) Is there an evaluation with data (what, numbers)? (4) Is there a threats-to-validity or limitations section? (5) Are artifacts/code publicly available (link)?"

> **P3 (10 Dec 2026, verbatim)** – "1 tell me the things if i should include it or not 2 we ca exclude it if you recomend"
> **P4 (10 Dec 2026, verbatim)** – "ok confirmo"
> *(the author asked for the arguments for and against the borderline studies and then confirmed the decisions)*

> **P5 (10 Dec 2026, verbatim)** – "se nao se qualificam retira"
> *(if they do not qualify, remove them: studies below the quality threshold of 2.5 were excluded)*

> **R4 (reconstructed¹)** – For each included study, extract: reference, venue, year, peer-review status, study type, specification format, level of rigour, evaluation method, metrics, main findings, limitations and the research questions (RQ1–RQ3) it answers.

## Phase 5 – Writing and final version
The author dictated the abstract, introduction, related work and conclusion, and directed the revision of the paper according to the professor's comments.

> **R5 (reconstructed¹)** – Transcribe the text I dictate for the [abstract / introduction / related work / conclusion] in English. Keep my words and structure; correct only grammar and spelling, and do not add content.

> **P6 (10 Dec 2026, verbatim)** – (the professor's annotated v2 attached) "this was the previous one include all the corrections"

> **P7 (15 Dec 2026, verbatim)** – "agora estamos a preparar para a versão final … temos que incluir todos os prompts e também que tem que ser tudo replicável"
> **P8 (15 Dec 2026, verbatim)** – (the professor's comments pasted) "we have to improve all of this for v3/final version"

## Division of work

| Phase | Author (decisions) | AI assistant (support) |
|---|---|---|
| Topic, RQs, scope | Chose the topic, wrote the RQs, defined the scope | Discussed options when asked |
| Criteria and quality questions | Approved IC/EC and the 2.5 threshold; imposed the peer-review rule | Proposed wording; formatted tables |
| Searches | Approved the databases; signed in with institutional access; ran the ACM DL search | Executed and exported the other queries |
| Screening | Decided every inclusion and exclusion | De-duplication script; proposed decisions with reasons |
| Full-text assessment | Reviewed every proposal; decided the studies to keep | Read the full texts; proposed scores and extraction |
| Writing | Dictated and rewrote the text; approved the final version | Drafted other parts from the author's decisions; edited language |

¹ **Reconstructed prompts.** The conversations of 26 Nov – 3 Dec 2026 were not preserved. Prompts marked R were written on 15 Dec 2026 to reproduce the results of that phase; they are not verbatim. Running them with the same inputs reproduces the data in [`screening/screening_openalex_ieee_2026-11-26_original.csv`](screening/screening_openalex_ieee_2026-11-26_original.csv).
