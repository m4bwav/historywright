# hw.py commands

Back to [SKILL.md](../SKILL.md). `python scripts/hw.py <command> ...`; every command prints one JSON object and
exits 1 with `{"ok": false, "error": ...}` on failure; a missing argument or unknown option prints
argparse's usage on stderr and exits 2. Home folder: `HW_HOME` when set; else a
`.historywright/` folder in the working directory when one exists (that project's cache, fetch log and page store;
keys, the DILA table and the pace file stay in `~/.historywright`, unless the folder has its own `config.json`); else
`~/.historywright`. `doctor` shows which (`home_from`: HW_HOME, project or user). `HW_FIXTURES=<dir>` answers HTTP from
`<dir>/index.json` (tests, evals); `HW_RECORD=<dir>` saves live responses in that shape. `--lang` (default `en`) works on every `wd` and `wp`
command.

| Command | Does |
|---|---|
| `doctor [--net]` | Python, home, contact, keys, registry, era outline, DILA table, cache size, pdftotext on PATH |
| `wd search "<name>" [--lang en] [--limit 7]` | Wikidata items for a name (QID, label, description) |
| `wd claims <QID> [--prop P569,P570]` | every statement with rank, decoded date (calendar, precision, EDTF, JDN range, flags), qualifiers, references; notes on disputes and unreferenced values |
| `wd entity <QID>` | label, description, aliases, Wikipedia titles; proves a QID exists |
| `wd sparql "<query or file>" [--scholarly] [--v1]` | WDQS v2 (QLever), main or scholarly graph; `--v1` uses the old Blazegraph service until June 2027; warns on `wdt:` with time properties and on Blazegraph-only syntax |
| `wp summary "<Title>"` | extract and the article's QID (finder only) |
| `wp refs "<Title>" [--near "<phrase>"] [--limit 40]` | the footnotes (text, links, DOIs, ISBNs), or only those cited in the sentence holding the phrase |
| `wp search "<query>"`, `wp assess "<Title>"` | article search; quality class and redirects |
| `place search "<name>" [--source pleiades\|chgis\|whg\|wikidata\|ohm] [--year N]` | gazetteer hits with `[lon, lat]`, names, periods, licence. `--year -44` is 44 BC. `ohm` (OpenHistoricalMap, only when named): dated boundaries and places matching the exact name or English name (`Kingdom of Prussia`), with `start_date`, `end_date` and the QID, kept to features that existed in `--year` |
| `place pleiades <id>` | one Pleiades place |
| `oa search "<topic>" [--page N] [--filter ...]` | OpenAlex works (page 2+ needs the free key) |
| `doi <DOI> [--title --author --year]` | Crossref, then OpenAlex; `all_match` false means a blended or wrong reference, unless the warning says only the year differs: then read the year printed on the work |
| `src <id> "<query>" [--detail N]` | any registry source with a JSON search; `--detail` fetches records (museum objects) |
| `cal date "<date>" [--cal julian\|gregorian] [--country GB] [--cjk]` | read a date (BC/AD, ISO astronomical, AUC, AH with Hijri month names, Kalends/Nones/Ides, O.S./N.S.; `c.` or `circa` adds EDTF `~`) to JDN, Julian, Gregorian, AUC, tabular Islamic, EDTF |
| `cal jdn <n> [--cjk]` | every calendar's reading of one day |
| `cal span "<start>" "<end>"` | exact days, years, months and days between two dates |
| `cal born AGE@DATE ... [born:DATE]` | first and last possible day of birth for each stated age (`34@1900-06-01`, `8m@1850-06-01`), the days that fit the most records, and how far the others are off |
| `cal era <name>`, `cal cjk <date>` | East Asian eras (every match) and era dates to Western dates; `cal setup` builds the table |
| `cache get "<question>" [--max-age DAYS]`, `cache put <entry.json>`, `cache list` | researched answers with sources and retrieval dates |
| `verify url <url>...` | live, dead (with archived copy), likely_hallucinated, unknown |
| `verify quote --url U --quote "..." [--refetch]` | is the quote a span of the page (exact or normalised; `...` splits). PDFs: pdftotext when on PATH, else a built-in reader; spacing is ignored as a last step for quotes of 20+ letters; a quote in modern spelling matches pre-1800 OCR that reads the long s as "f" (`match` says so); `found: null` = no readable text (a scan); two-column PDFs read in stream order, so a quote that crosses a column break may not match; an Internet Archive `stream/ITEM/FILE.txt` URL is read from `download/ITEM/FILE.txt` (stream serves a viewer page) |
| `fetch <url> [--find "<word>"]... [--refetch]` | read a page into the run's page store and fetch log (so `verify sources` accepts it) and write its text to a `.txt` file to read; `--find` counts a word or phrase and shows it in context, also in its long-s spellings for pre-1800 OCR ("fhot" for "shot"). `verify url` stores nothing |
| `verify doi <DOI> --title --author --year`, `verify qid <QID> [--label]` | does the reference exist and match |
| `verify sources <sources.json> [--offline] [--any-url]` | every source fetched this run, every quote in its page, independence and corroboration |
| `verify words <text file> --year N [--limit 400]` | an English text said to be from year N (1720 to 1979): the words and pairs that print hardly knew around then (under 2% of their later peak) and that became common 50 years later or more; `younger` lists them (the pairs that hold a listed word stand under it as `also_in`), a text that is not English is refused, `asked` and `not_asked` say how much was covered. How to read it: [authenticity.md](authenticity.md) |
| `verify answer <draft.md>` | advisory: passives of killing, removal or seizure with no "by" actor in the clause; always `ok` |
| `pack init <dir> --question "..." [--name] [--period] [--commercial] [--mechanism]` | scaffold a research pack (historywright-pack); `--mechanism` (a machine or a building with machinery) sets `historywright.mechanism` and adds the Mechanism section, with its Water path subsection, to anachronism.md |
| `pack add-ref <dir> --image --page --title --licence --object-date --place --accession --institution` | download a reference image and record it; refuses a non-commercial licence in a commercial pack; a taken file name gets `-2`, `-3` (the same image again replaces its own entry, `replaced: true`); a long name keeps the accession's tail and a short hash. IIIF: `--image` a manifest plus `--canvas N` (1-based), or an image service or its `info.json`; `--ia ITEM --canvas N` reads an Internet Archive book page through its IIIF manifest (and fills `--page`); `--size` caps the long side (default 2000, kept within the service's limits); the entry records `iiif` |
| `pack csl <dir>` | sources.json as CSL-JSON for Zotero |
| `validate-pack <dir> [--network]` | the pack contract (files, EDTF, QIDs, RFC 7946, licences, completeness, unedited template text, the Mechanism section when `historywright.mechanism` is true, `<fill: ...>` placeholders left in anachronism.md) |
| `probe [--only id,id]` | call every registry endpoint; ok, moved, gone, blocked, unreachable |
| `keys status [--offline]`, `keys contact --set ADDR`, `keys openalex --email ADDR [--yes]`, `keys whg [--token T] [--no-browser]` | optional free keys |
| `lint [--ids]` | registry and era outline checks |
