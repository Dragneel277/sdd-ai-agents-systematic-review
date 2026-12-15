# Registo de pesquisa: Scopus e Web of Science

Data: quinta-feira, 10 de dezembro de 2026, cerca das 22:15 (hora de Lisboa). Acesso institucional pela rede do ISEC (WoS: "Access provided by b-on").

## 1. Scopus

- Interface: Scopus, Advanced search (https://www.scopus.com/search/form.uri?display=advanced)
- Comando exato:

```
TITLE-ABS ( ( "spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code" ) AND ( "large language model*" OR llm OR llms OR "coding agent*" OR "AI agent*" OR agentic OR "code generation" OR "AI-assisted" ) ) AND PUBYEAR > 2022 AND PUBYEAR < 2027 AND ( LIMIT-TO ( DOCTYPE , "ar" ) OR LIMIT-TO ( DOCTYPE , "cp" ) ) AND ( LIMIT-TO ( LANGUAGE , "English" ) )
```

- Campos: título e resumo (TITLE-ABS). Filtros no próprio comando: 2023–2026; Article ou Conference Paper; inglês.
- Resultado: **82 documentos** (22 artigos, 60 conference papers). O separador "Preprints" do Scopus não foi usado.
- Lista completa: `scopus_82.tsv` (com o EID de cada registo).

## 2. Web of Science Core Collection

- Interface: Web of Science, Advanced Search, Query Builder (https://www.webofscience.com/wos/woscc/advanced-search), edições: All
- Comando exato:

```
TS=(("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code") AND ("large language model*" OR LLM OR LLMs OR "coding agent*" OR "AI agent*" OR agentic OR "code generation" OR "AI-assisted")) AND PY=(2023-2026) AND DT=(Article OR Proceedings Paper) AND LA=(English)
```

- Campos: TS = título, resumo, author keywords e Keywords Plus. Filtros no próprio comando: ano 2023–2026; Article ou Proceedings Paper; inglês.
- Resultado: **44 registos** (12 Article, 32 Proceeding Paper).
- Lista completa: `wos_44.tsv` (com o UT/WOS de cada registo).

## 3. De-duplicação

- Método: comparação de títulos normalizados (sobreposição de palavras ≥ 75%), conferida à mão, contra `SI_screening_final.csv` (OpenAlex + IEEE Xplore + outros, 26 nov) e entre as duas bases.
- Scopus: 26 já tinham sido triados a 26 nov → **56 novos**.
- WoS: 37 também estão no Scopus; nenhum dos outros 7 estava na triagem anterior → **7 novos**.
- **Total de registos novos: 63.**

## 4. Triagem dos 63 novos (proposta do Claude, a confirmar pelo Ruben)

| Fase | N.º |
|---|---|
| Excluídos pelo título | 51 |
| Excluídos pelo resumo | 8 |
| Dúvida, decisão do Ruben | 2 |
| Passam a texto integral | 2 |

Decisão e motivo de cada registo: `triagem_scopus_wos.csv`.

## 5. Contagens PRISMA provisórias (a fechar depois do texto integral)

- Identificação: OpenAlex 280 + IEEE Xplore 25 + outros 5 + **Scopus 82 + WoS 44** = **436**
- Duplicados removidos: 29 + 26 + 37 = **92** → **344** títulos triados

## 6. Exportações e textos integrais (10 dez, ~22:30, rede do ISEC)

- **WoS:** exportados os 44 registos (`exports_wos_44.xls`) para Excel (Author, Title, Source, Abstract). O ficheiro `savedrecs.xls` ficou nas Transferências do PC do Ruben.
- **Scopus:** exportados os 82 registos em CSV, com todos os campos (resumos, palavras-chave, DOI), depois de o Ruben iniciar sessão com a conta Elsevier a21270782@isec.pt. A pesquisa foi corrida de novo antes de exportar e deu os mesmos 82. Ficheiro: `exports_scopus_82.csv` (78 com DOI).
- **Textos integrais pagos descarregados com o acesso do ISEC** (IEEE Xplore), para a avaliação de qualidade:
  - `SI_SpecDrivenAI_ICSME2026.pdf`
  - `SI_Luthy_RE2026.pdf`
  - `SI_Takeda_IISA2026.pdf`
  - `SI_Puangjai_JCSSE2026.pdf`
  - `SI_Korn_RE2025.pdf`
- **Não obtidos:**
  - "Specification-Driven Application Skeleton Generation…" (LNCS/MEDI): o ISEC não tem acesso.
  - SciOn (ACM): já obtido. O Ruben passou a verificação anti-bot e guardou o PDF (`SI_SciOn_PEARC2026.pdf`, 8 pp.).

## 7. Indexação dos 17 estudos incluídos (prova de revisão por pares), 10 dez, ~22:25

- Scopus, comandos exatos: `DOI(…) OR DOI(…) …` com os 17 DOIs. Os 6 que não apareceram à primeira foram procurados de novo sem filtros.
- **12 dos 17 estão indexados no Scopus:**
  - From Vibe to Spec (ASE)
  - LLM-Assisted Repository-Level Generation (FSE)
  - WiseSpec (ASE)
  - Spec-Graph (workshop do ASE)
  - A Spec-Driven Workflow… (LLM4Code)
  - Puangjai (JCSSE)
  - Takeda (IISA)
  - Lüthy (RE)
  - Korn (RE)
  - Ullrich (RE)
  - Wei (RE)
  - Spec-Driven AI (ICSME)
- **5 não estão no Scopus nem na WoS** (WoS: `DO=(…)`, 0 resultados):
  - Benchmarking Planning (MDPI Eng. Proc.)
  - Grounding AI Agents in Contracts (workshop SDD Life Cycle, ACM)
  - CARET (Procedia CS)
  - COSPEC (MDPI Software)
  - Beyond Code Generation (SBES)

  Todos têm DOI de editora e revisão por pares declarada, mas convém confirmar com o professor se contam.
- SYSSPEC (USENIX FAST 2026) está indexado no Scopus e na WoS.

## 8. IEEE Xplore (pesquisa refeita) e ACM Digital Library, 10 dez, ~22:35

**IEEE Xplore**
- Interface: Command Search, com o intervalo de anos 2023–2026 (`ranges=2023_2026_Year`).
- O IEEE não aceita `*` dentro de expressões entre aspas, por isso as formas no singular e no plural estão escritas uma a uma.
- Comando exato:

```
(("Document Title":"spec-driven" OR "Document Title":"specification-driven" OR "Document Title":"specification-guided" OR "Document Title":"spec-first" OR "Document Title":"requirements-driven" OR "Document Title":"requirements-to-code" OR "Abstract":"spec-driven" OR "Abstract":"specification-driven" OR "Abstract":"specification-guided" OR "Abstract":"spec-first" OR "Abstract":"requirements-driven" OR "Abstract":"requirements-to-code") AND ("Document Title":"large language model" OR "Document Title":"large language models" OR "Document Title":LLM OR "Document Title":LLMs OR "Document Title":"coding agent" OR "Document Title":"coding agents" OR "Document Title":"AI agent" OR "Document Title":"AI agents" OR "Document Title":agentic OR "Document Title":"code generation" OR "Document Title":"AI-assisted" OR "Abstract":"large language model" OR "Abstract":"large language models" OR "Abstract":LLM OR "Abstract":LLMs OR "Abstract":"coding agent" OR "Abstract":"coding agents" OR "Abstract":"AI agent" OR "Abstract":"AI agents" OR "Abstract":agentic OR "Abstract":"code generation" OR "Abstract":"AI-assisted"))
```

- Resultado: **35** registos (eram 25 a 26 nov). Exportação: `exports_ieee_35.csv`.
- 34 já estavam noutras fontes; 1 é novo e foi excluído pelo título.
- O PDF de "Enhancing Specification-Driven Development with LLM-Generated Transition Diagrams" (IIAI-AAI 2026) foi descarregado com o acesso do ISEC. Estava pendente desde a v2 (screening #48, "Check full text"): `SI_TransitionDiagrams_IIAI2026.pdf`.

**ACM Digital Library**
- Pesquisa feita pelo Ruben no Chrome dele, porque a ACM bloqueia o acesso automático.
- Coleção: ACM Full-Text (`expand=dl`). Anos: 2023–2026.
- Comando exato (campo AllField):

```
(Title:("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code") OR Abstract:("spec-driven" OR "specification-driven" OR "specification-guided" OR "spec-first" OR "requirements-driven" OR "requirements-to-code")) AND (Title:("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents" OR "AI agent" OR "AI agents" OR agentic OR "code generation" OR "AI-assisted") OR Abstract:("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents" OR "AI agent" OR "AI agents" OR agentic OR "code generation" OR "AI-assisted"))
```

- Resultado: **32** registos. Exportação: `exports_acm.bib` (BibTeX).
- 19 já estavam noutras fontes; 13 são novos:
  - 9 excluídos pelo título;
  - 2 excluídos pelo resumo;
  - 2 passam a texto integral (Serverless Workflows; BAPI), ambos em acesso aberto.
