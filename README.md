# Spec-Driven Development with AI Agents: A Systematic Review (replication package)

Replication package of the paper *Spec-Driven Development with AI Agents: A Systematic Review* by **Ruben Pires Ferreiro** (Coimbra Institute of Engineering, ISEC, Polytechnic University of Coimbra; a21270782@isec.pt), written for the Industrial Seminars course of the M.Sc. in Computer Engineering – Software Development.

Every number reported in the paper can be traced to a file in this repository.

## Contents

| Folder | Content | Paper |
|---|---|---|
| [`search/`](search/) | Exact search commands for the five sources and the result lists of each database (title, year, venue, DOI, ID) | Sec. III-B, Table II |
| [`screening/`](screening/) | Screening decisions with the reason for every record, and the 20 included studies | Sec. III-D, Fig. 2, Table V |
| [`quality/`](quality/) | Q1–Q5 scores, total, decision (threshold 2.5) and the justification of every score | Sec. III-E, Table VI |
| [`extraction/`](extraction/) | Data extraction per study (RQ1–RQ3) | Sec. V, Table VII |
| [`prisma/`](prisma/) | PRISMA 2020 diagram (editable HTML and PNG) | Fig. 2 |
| [`scripts/`](scripts/) | `dedup.py` (de-duplication) and `render_prisma.py` | — |
| [`PROMPTS.md`](PROMPTS.md) | How the review was carried out, the division of work and the essential prompts; prompt log in `prompts/appendix_prompt_log.md` | Appendix A |

## How to reproduce

1. **Search.** Run the commands in [`search/SEARCH_COMMANDS.md`](search/SEARCH_COMMANDS.md). Databases keep indexing new papers, so counts grow over time; use the dated result lists in `search/results/` to verify the numbers of the paper.
2. **De-duplication.** `python scripts/dedup.py`. Expected: Scopus 56, WoS 7, IEEE Xplore 1 and ACM DL 13 new records (77 in total).
3. **Screening.** Apply the criteria of Table III of the paper and compare with `screening/`.
4. **Quality.** Apply Q1–Q5 (0 / 0.5 / 1; threshold 2.5) and compare with `quality/quality_assessment.csv`.

## PRISMA counts

| Stage | n |
|---|---|
| Records identified (OpenAlex 280, IEEE Xplore 25 + 35, Scopus 82, WoS 44, ACM DL 32, snowballing 5) | 503 |
| Duplicates removed (29 + 26 + 37 + 34 + 19) | 145 |
| Titles screened / excluded | 358 / 220 |
| Abstracts screened / excluded | 138 / 46 |
| Full texts sought / not retrieved | 92 / 2 |
| Full texts assessed / excluded | 90 / 70 |
| **Studies included** | **20** |

## Notes
- Full texts of the studies are not redistributed (copyright); every study is identified by its DOI.
- Some intermediate files (screening, quality, extraction, full prompt log) are in Portuguese, the author's working language; column names are self-explanatory.

## License
Data and scripts: CC BY 4.0. Please cite the paper when reusing them.
