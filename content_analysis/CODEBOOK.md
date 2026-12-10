# Codebook: Los Angeles Times targeted-search articles, 1965–1979

Unit of analysis: one article returned by the targeted ProQuest search
`("illegal alien*" OR undocumented) AND (birth* OR babies OR pregnan*) AND (taxpayer* OR welfare)`
(96 results, 1965–1979). Every article is read in full before it is coded. Keyword matches alone are never used to assign a code.

| Variable | Values | Rule |
|---|---|---|
| `doc_id` | ProQuest document ID | From the article URL |
| `date`, `title`, `section`, `pages` | as printed | From ProQuest record |
| `duplicate_of` | doc_id or blank | Same story in another edition. Code only the first; duplicates are excluded from counts |
| `about_immigration` | 1 / 0 | Article's main subject is immigration, immigrants, or immigration policy |
| `cost_frame` | 1 / 0 | Article presents immigrants' use of public money (welfare, health care, schools, taxes) as a public cost or burden, whether it endorses or disputes that claim |
| `births_children_cost` | 1 / 0 | Article specifically presents **births, pregnancy, or children** of undocumented immigrants as a cost to taxpayers or public programs |
| `mexican_women` | 1 / 0 | Article names Mexican or Mexican-origin women (or mothers) in connection with births or public costs |
| `stance` | endorses / reports / disputes / NA | How the article treats the cost claim: repeats it without challenge, reports it alongside other views, or challenges it with evidence. NA if `cost_frame` = 0 |
| `sterilization` | 1 / 0 | Article mentions sterilization or birth control |
| `note` | free text | One sentence in the coder's own words describing what the article says about cost (no copied text) |

Reliability: a second reading of a random 20% of articles, recoded blind, with percent agreement reported for `cost_frame` and `births_children_cost`.
