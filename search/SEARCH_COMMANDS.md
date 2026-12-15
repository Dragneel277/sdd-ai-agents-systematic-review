# Search commands (exact)

Concept groups used in every source:
- **A (specification):** "spec-driven", "specification-driven", "specification-guided", "spec-first", "requirements-driven", "requirements-to-code"
- **B (LLM coding):** "large language model(s)", LLM(s), "coding agent(s)", "AI agent(s)", agentic, "code generation", "AI-assisted"

| Source | Date | Results | File |
|---|---|---|---|
| OpenAlex (API, title and abstract, 2023–2026) | 26 Nov 2026 | 280 | screening/screening_openalex_ieee_2026-11-26_original.csv |
| IEEE Xplore (first search) | 26 Nov 2026 | 25 | same file |
| Scopus | 10 Dec 2026 | 82 | results/scopus_2026-12-10.csv |
| Web of Science Core Collection | 10 Dec 2026 | 44 | results/wos_2026-12-10.csv |
| IEEE Xplore (repeated) | 10 Dec 2026 | 35 | results/ieee_xplore_2026-12-10.csv |
| ACM Digital Library | 10 Dec 2026 | 32 | results/acm_dl_2026-12-10.csv |
| Snowballing | 26 Nov 2026 | 5 | screening file |

Result files contain title, year, venue, DOI and database ID only; abstracts from the database exports are not redistributed.

## OpenAlex
Re-runnable link (returned 383 records on 15 Dec 2026, because new papers keep being indexed):
```
https://api.openalex.org/?oql=get works from 2023–2026 with ((LLM OR LLMs OR stemmed "AI agent" OR stemmed "AI agents" OR stemmed "AI-assisted" OR stemmed "code generation" OR stemmed "coding agent" OR stemmed "coding agents" OR stemmed "large language model" OR stemmed "large language models" OR agentic) AND (stemmed "requirements-driven" OR stemmed "requirements-to-code" OR stemmed "spec-driven" OR stemmed "spec-first" OR stemmed "specification-driven" OR stemmed "specification-guided")) in the title or abstract
```

## Scopus (Advanced search)
```
TITLE-ABS ( ( "spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code" ) AND ( "large language model*" OR llm OR llms OR "coding agent*" OR "AI agent*" OR agentic OR "code generation" OR "AI-assisted" ) ) AND PUBYEAR > 2022 AND PUBYEAR < 2027 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

## Web of Science Core Collection (Advanced Search, all editions)
```
TS=(("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code") AND ("large language model*" OR LLM OR LLMs OR "coding agent*" OR "AI agent*" OR agentic OR "code generation" OR "AI-assisted")) AND PY=(2023-2026) AND DT=(Article OR Proceedings Paper) AND LA=(English)
```

## IEEE Xplore (Command Search, ranges=2023_2026_Year)
```
(("Document Title":"spec-driven" OR "Document Title":"specification-driven" OR "Document Title":"specification-guided" OR "Document Title":"spec-first" OR "Document Title":"requirements-driven" OR "Document Title":"requirements-to-code" OR "Abstract":"spec-driven" OR "Abstract":"specification-driven" OR "Abstract":"specification-guided" OR "Abstract":"spec-first" OR "Abstract":"requirements-driven" OR "Abstract":"requirements-to-code") AND ("Document Title":"large language model" OR "Document Title":"large language models" OR "Document Title":LLM OR "Document Title":LLMs OR "Document Title":"coding agent" OR "Document Title":"coding agents" OR "Document Title":"AI agent" OR "Document Title":"AI agents" OR "Document Title":agentic OR "Document Title":"code generation" OR "Document Title":"AI-assisted" OR "Abstract":"large language model" OR "Abstract":"large language models" OR "Abstract":LLM OR "Abstract":LLMs OR "Abstract":"coding agent" OR "Abstract":"coding agents" OR "Abstract":"AI agent" OR "Abstract":"AI agents" OR "Abstract":agentic OR "Abstract":"code generation" OR "Abstract":"AI-assisted"))
```

## ACM Digital Library (ACM Full-Text collection, AfterYear=2023, BeforeYear=2026, field AllField)
```
(Title:("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code") OR Abstract:("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code")) AND (Title:("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents" OR "AI agent" OR "AI agents" OR agentic OR "code generation" OR "AI-assisted") OR Abstract:("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents" OR "AI agent" OR "AI agents" OR agentic OR "code generation" OR "AI-assisted"))
```
