# Changelog: historywright

Every change to [README.md](README.md) and its companions, newest first, each with the reason. Reasons cite findings in [RESEARCH.md](RESEARCH.md) (`R-`), lessons in [LEARNINGS.md](LEARNINGS.md) (`L-`), and test runs in [TESTS.md](TESTS.md) (`T-`). State in `evergreen.json`. Protocol: MAINTENANCE.md.

Entry shape: `### C-YYYYMMDD-n · date · one-line summary`, then `because:` (IDs or "user request"), `files:` (file and section), and a sentence on what changed. Cite section headings, not line numbers.

## Releases

- 0.10.1 · 2027-01-02: C-20270102-1, one recorded story is not the habit of a group.
- 0.10.0 · 2027-01-01: C-20270101-2, is this document genuine: `verify words` and a page on testing a letter, a diary or a photograph.
- 0.9.0 · 2027-01-01: C-20270101-1, private persons: birth dates from stated ages, and a page on records.
- 0.8.3 · 2026-12-22: C-20261222-1, the help explains every command.
- 0.8.2 · 2026-12-21: C-20261221-1, Getty search works again, Wikidata SPARQL on the new service.
- 0.8.1 · 2026-12-05 (owner: tag without asking, 2026-10-26): C-20261205-1, budget counts only read text.
- 0.1.0 (2026-10-18): first release, C-20261017-1 to C-20261018-4. https://github.com/m4bwav/historywright/releases/tag/v0.1.0
- 0.2.0 (2026-10-18): C-20261018-5 to C-20261018-10. https://github.com/m4bwav/historywright/releases/tag/v0.2.0
- 0.3.0 (2026-10-24): C-20261021-1 to C-20261023-3 (the tag was cut before PR #21 merged, so C-20261024-1 and -2 were not in it). https://github.com/m4bwav/historywright/releases/tag/v0.3.0
- 0.4.0 (2026-11-01): C-20261024-1 to C-20261101-2. https://github.com/m4bwav/historywright/releases/tag/v0.4.0
- 0.5.0 (2026-11-01): C-20261101-3 to C-20261101-8. https://github.com/m4bwav/historywright/releases/tag/v0.5.0
- 0.5.1 (2026-11-01): C-20261101-9 and -10. https://github.com/m4bwav/historywright/releases/tag/v0.5.1
- 0.6.0 (2026-11-02): C-20261102-1 and -2. https://github.com/m4bwav/historywright/releases/tag/v0.6.0
- 0.6.1 (2026-11-02): C-20261102-3 and -4. https://github.com/m4bwav/historywright/releases/tag/v0.6.1
- 0.7.0 (2026-11-13): C-20261113-1 and -2. https://github.com/m4bwav/historywright/releases/tag/v0.7.0
- 0.7.1 (2026-11-17): C-20261117-1 and -2. https://github.com/m4bwav/historywright/releases/tag/v0.7.1
- 0.8.0 (2026-11-19): C-20261119-1 and -2. https://github.com/m4bwav/historywright/releases/tag/v0.8.0

## Changes

### C-20270102-1 · 2027-01-02 · one recorded story is not the habit of a group (0.10.1)
- because: R-20270102-1
- files: skills/historywright/SKILL.md (Step 7: the answer's form and one rule), version fields
- The form of the answer now says whom a sentence may be about: one person's story stays under that person's name. A question about a group that only single stories answer gets those stories by name and the remark that how usual this was is not known.

### C-20270101-2 · 2027-01-01 · is this document genuine: `verify words` and references/authenticity.md (0.10.0)
- because: R-20270101-2
- files: skills/historywright/scripts/hw_words.py (new), hw.py (`verify`), skills/historywright/references/authenticity.md (new), references/cli.md, SKILL.md (description, Step 1), skills/historywright-pack/SKILL.md (Step 4), skills/historywright-sources/references/registry.json (google-ngrams), README.md, AGENTS.md, evals/evals.json (outcome-letter-genuine), tests/test_hw.py, version fields
- `hw.py verify words FILE --year N` names the words and pairs of an English text that print hardly knew at its date and used much later, with the decade each became common. The new page covers where a document comes from, what can be tested without the object, photographs, how to read the flags and what to say when it is not settled. Packs use the same command on period dialogue. A word and the pairs it stands in are one find; a text that is not English is refused; a UTF-16 file is read.

### C-20270101-1 · 2027-01-01 · people in no encyclopedia: `cal born` and references/family.md (0.9.0)
- because: R-20270101-1
- files: skills/historywright/scripts/hw_dates.py, hw.py (`cal`), skills/historywright/references/family.md (new), references/cli.md, SKILL.md (description, Step 6), README.md, tests/test_hw.py, version fields
- `hw.py cal born AGE@DATE ...` gives the possible days of birth for each stated age, the days that fit the most records and how far the others are off. The new page covers the question, a statement that can be false, census days, namesakes, searches that found nothing, the search log and what to say at the end. The other `cal` commands now refuse a third value instead of dropping it. A day that does not exist (31 June, month 13) is refused instead of moving the window, and a note names the calendar when a record is Julian. The page says where enslaved ancestors stand before 1870 and what differs outside the US.

### C-20261222-1 · 2026-12-22 · the help explains every command (0.8.3)
- because: `--help` is what an agent reads first, and it printed bare names there, so what a command does had to be guessed or read from the source
- files: skills/historywright/scripts/hw.py, tests/test_hw.py, version fields
- `--help` explains all 16 commands. A test fails when a command has no such line.

### C-20261221-1 · 2026-12-21 · Getty search works again; Wikidata SPARQL moves to the new service
- because: R-20261221-1, R-20261221-2
- files: skills/historywright-sources/references/registry.json (getty-vocab, wikidata, wdqs scholarly, persee), skills/historywright-sources/references/recipes.md (Wikidata), skills/historywright/scripts/hw.py, hw_sources.py and hw_net.py, skills/historywright/references/cli.md, tests/test_hw.py
- `hw.py src getty-vocab` queries the relaunched endpoint with an exact term match, and quotes in the search text are dropped. `hw.py wd sparql` uses WDQS v2, names the endpoint in its answer and warns on Blazegraph-only syntax; `--v1` reaches the old service until June 2027.

### C-20261205-1 · 2026-12-05 · Budget counts only read text (0.8.1)
- because: user request (yellow size rows came from scripts and content that never enter the model's context)
- files: scripts/budget.py
- The size budget counts only what an agent reads. The installed-folder KB row is now "readable markdown in skills/, KB" (.md and .txt under skills/, evals and fixtures excluded; green 100, yellow 175, 67 KB today). Raw installed size, tracked repository size and the largest file under skills/ are info rows: printed, never yellow, red only past an accident ceiling (installed 5 MB, repository 20 MB, any file under skills/ 1 MB). No skill content changed.

### C-20261119-2 · 2026-11-19 · Version 0.8.0: Loewen checks
- because: release C-20261119-1
- files: .claude-plugin/plugin.json (version), skills/historywright/scripts/hw_net.py (VERSION)
- Minor bump: new advisory check in `hw.py verify answer`.

### C-20261119-1 · 2026-11-19 · Loewen: agentless-harm lint, motive sources, myth labels, textbook rank
- because: R-20261119-1
- files: skills/historywright/scripts/hw_check.py (`agentless_harm`), skills/historywright/scripts/hw.py (`verify answer`), tests/test_hw.py (`test_agentless_harm_lint`), skills/historywright/references/method.md (Reading a source, Source hierarchy, Disagreement), skills/historywright/references/answer-format.md (Shape), skills/historywright/references/cli.md, skills/historywright/SKILL.md (Step 7)
- New advisory `hw.py verify answer` lists passives of killing, removal or seizure with no "by" actor. Sourcing asks purpose, audience and the missing viewpoint; close reading names loaded words and needs a document for motive claims; silence noted; textbooks and markers rank below other tertiary sources on contested topics; contested numbers as attributed ranges; myth corrections labelled `contradicted` or `unverifiable` with evidence; "who was X" covers the later life.

### C-20261117-2 · 2026-11-17 · Version 0.7.1: map-reading section
- because: release C-20261117-1
- files: .claude-plugin/plugin.json (version), skills/historywright/scripts/hw_net.py (VERSION)
- Patch bump: reference text only, no change to commands or output.

### C-20261117-1 · 2026-11-17 · Method: reading an old or national map as a source
- because: R-20261117-1 (Akerman, Decolonizing the Map, 2017; Leuenberger and Schnell, The Politics of Maps, 2020); book rules, unverified on our tools
- files: skills/historywright/references/method.md (new Reading an old or national map)
- Seven checks: maker and audience, boundaries drawn before they existed, names by date and authority, legal status and equal visual weight of lines, editions and omissions against a same-date source, provenance chain, copied maps carry older information. Stolen-map registries left out: no live registry verified.

### C-20261113-2 · 2026-11-13 · Version 0.7.0: role and removes fields, principle tests
- because: release C-20261113-1
- files: .claude-plugin/plugin.json (version), skills/historywright/scripts/hw_net.py (VERSION)
- Minor bump: `verify sources` gains a warning and sources gain two optional fields.

### C-20261113-1 · 2026-11-13 · Method from The Craft of Research: role of the passage, removes, principles, limiting conditions
- because: R-20261113-1 (Booth, Colomb and Williams, The Craft of Research, 3rd ed., 2008); book rules, unverified on our tools except the role warning, measured on 71 existing sources (all lack it, so one summary line)
- files: skills/historywright/references/method.md (Reading a source, Independence, Disagreement, new Arguments that rest on a principle, Stopping early), skills/historywright/references/answer-format.md (Shape), skills/historywright/SKILL.md (Steps 7 and 8), skills/historywright-pack/references/contract.md (sources.json), skills/historywright/scripts/hw_check.py (`check_sources`), tests/test_hw.py (`test_role_warning_is_one_line_and_never_fails`)
- Sources take optional `role` (asserted, conceded, rejected) and `removes`; `verify sources` warns in one line when sources lack a role and never fails on it. method.md adds the role check, the removes count, why scholars differ and what would settle it, a five-test section for inferences from silence, analogy or a rule, and a misreading check before correcting a source. The confidence reason becomes a limiting condition where one exists, precision stays at the source's, and "many historians" becomes names or a count. The causal-questions note was left out (Open questions).

### C-20261102-4 · 2026-11-02 · Version 0.6.1: DPLA probe
- because: release C-20261102-3
- files: .claude-plugin/plugin.json (version), skills/historywright/scripts/hw_net.py (VERSION)
- Version 0.6.1 ships the DPLA probe (no change to commands or output, so a patch).

### C-20261102-3 · 2026-11-02 · DPLA gets a keyed probe
- because: HANDOFF Next 3 (`hw.py lint` warned "dpla: no probe"); R-20261102-1
- files: skills/historywright-sources/references/registry.json (dpla probe), tests/test_hw.py (`test_probe_keyed_source`)
- `hw.py probe` now checks DPLA's items endpoint with one result and expects a `docs` list; without a key the row is `skipped`, as for other keyed sources. Live run 2026-11-02: ok. Lint no longer warns.

### C-20261102-2 · 2026-11-02 · Version 0.6.0: DPLA search
- because: release C-20261102-1
- files: .claude-plugin/plugin.json (version), skills/historywright/scripts/hw_net.py (VERSION)
- Version 0.6.0 ships `hw.py src dpla` (a new keyed source, so a minor bump).

### C-20261102-1 · 2026-11-02 · DPLA becomes a keyed search source
- because: R-20261102-1; HANDOFF Next 3
- files: skills/historywright-sources/references/registry.json (dpla), skills/historywright/scripts/hw_net.py (`get_key`, `ENV_KEYS`), skills/historywright/scripts/hw.py (`keys status`), README.md (keys), ai-docs/notes/api-keys-setup.md (optional extras), tests/test_hw.py and tests/fixtures/http (dpla)
- `hw.py src dpla QUERY` searches the Digital Public Library of America with a free key (`DPLA_API_KEY` or `keys.dpla` in the config) and returns title, date, creator, type, holder, rights category, the holder's page and the DPLA record link. `keys status` checks the key live. `get_key` also reads a key saved as a bare string, which a hand-edited config had and which crashed it.

### C-20261101-10 · 2026-11-01 · Version 0.5.1: Internet Archive stream text URLs
- because: HANDOFF Next 3 (release C-20261101-9 alone)
- files: .claude-plugin/plugin.json (version), skills/historywright/scripts/hw_net.py (VERSION)
- 0.5.1 ships C-20261101-9.

### C-20261101-9 · 2026-11-01 · Internet Archive stream text URLs read from download
- because: HANDOFF Next 3 (verify quote on `stream/ITEM/ITEM_djvu.txt` gave found:false where `download/` matched)
- files: skills/historywright/scripts/hw_check.py (ia_text_url, page_text, check_sources), skills/historywright/references/cli.md (verify quote), tests/test_hw.py (Pdf)
- `stream/ITEM/FILE.txt` serves a viewer page; `verify quote` and `fetch` now read `download/ITEM/FILE.txt` and say so in `source_text`, and `verify sources` accepts either URL in the fetch log. Checked live on Evans 1795.

### C-20261101-8 · 2026-11-01 · Version 0.5.0: long-s quotes, EDTF interval checks, measured claims, IIIF refs
- because: user request (release once the sawmill gaps were built)
- files: .claude-plugin/plugin.json (version), skills/historywright/scripts/hw_net.py (VERSION)
- 0.5.0 ships C-20261101-3 to -7.

### C-20261101-7 · 2026-11-01 · pack add-ref reads IIIF and Internet Archive pages
- because: HANDOFF Next 4 (sawmill-pack gaps: IIIF; Internet Archive plates)
- files: skills/historywright/scripts/hw_check.py (iiif_image, pack_add_ref), skills/historywright/scripts/hw.py (pack options), skills/historywright-pack/SKILL.md (step 3), skills/historywright/references/cli.md (pack add-ref), tests (PackChecks, IIIF fixtures)
- `--image` takes a IIIF Presentation 2/3 manifest with `--canvas`, or an Image API 2/3 service; `--ia ITEM --canvas N` resolves an Internet Archive page through iiif.archive.org (checked live on Evans 1795, canvas 301: a 2000 x 1148 JPEG). The size respects maxWidth, maxHeight and maxArea.
### C-20261101-6 · 2026-11-01 · sources.json takes measured claims
- because: HANDOFF Next 4 (sawmill-pack gap: drawing-measured claims)
- files: skills/historywright/scripts/hw_check.py (check_sources), skills/historywright-pack/references/contract.md (sources.json), tests/test_hw.py (Sources), ai-docs/decisions/2026-11-01-measured-claims.md
- A claim may carry `measured` (`scale`, `how`) and a sheet `locator` in place of a quote; `verify sources` checks those fields, skips the quote check and reports the claim as `measured`.

### C-20261101-5 · 2026-11-01 · validate-pack checks EDTF intervals
- because: HANDOFF Next 4 (sawmill-pack gap: EDTF intervals)
- files: skills/historywright/scripts/hw_dates.py (edtf_bounds), skills/historywright/scripts/hw_check.py (_interval_problems, date objects, timeline rows), skills/historywright-pack/references/contract.md (entities.json), tests/test_hw.py (Dates)
- Dates and timeline rows now fail on a backwards interval and on a `jdn` range outside the EDTF's days (Julian or Gregorian); the contract shows `1790/1840`, `1790~/1840`, `1790/..` and `../1840`.
### C-20261101-4 · 2026-11-01 · verify quote matches long-s OCR
- because: L-012, HANDOFF Next 4 (sawmill-pack gap: long-s OCR)
- files: skills/historywright/scripts/hw_check.py (quote_in), skills/historywright/SKILL.md (open the cited source), skills/historywright/references/cli.md (verify quote), tests/test_hw.py (Fetch)
- When the normalised match fails, `verify quote` folds every medial s to f in quote and page and tries again, so "slanted under the wheel" matches OCR's "flanted under the wheel"; the result says `long s read as f`.

### C-20261101-3 · 2026-11-01 · eras.md South Asia names a readable source on Satavahana chronology
- because: L-016, HANDOFF Next 1 (the SOAS and UW theses would not download)
- files: skills/historywright-sources/references/eras.md (South Asia)
- Shimada 2013 (Brill, open access on OAPEN) sets out the long and short Satavahana chronologies and the Sasan restrike that dates Nahapana and Gotamiputa; its OAPEN PDF fetched whole and two quotes checked exact with `verify quote`.

### C-20261101-2 · 2026-11-01 · Version 0.4.0: ships hw.py fetch, the Water path and the Commons filter
- because: the wiki run against v0.3.0 found `hw.py fetch` missing (the v0.3.0 tag sits on 5c39462, before PR #21)
- files: .claude-plugin/plugin.json and skills/historywright/scripts/hw_net.py (version 0.4.0), CHANGELOG.md (Releases), ai-docs/notes/2026-10-18-wiki-verify.py (default commit, three sections for 0.4.0)
- The Releases list now says what 0.3.0 really holds; 0.4.0 carries C-20261024-1, C-20261024-2 and C-20261101-1.

### C-20261101-1 · 2026-11-01 · Commons search returns images only; registry notes for the 403 hosts; cli.md on two-column PDFs
- because: R-20261101-1, HANDOFF Next 1 and 5 (open items)
- files: skills/historywright-sources/references/registry.json (commons search, gallica, dpla, hathitrust notes), skills/historywright/references/cli.md (verify quote), LEARNINGS.md (L-006)
- `src commons` adds `filetype:bitmap|drawing` to the search so PDFs and DjVu scans no longer come back among images. The notes record that hw.py's own User-Agent does not clear Gallica or QDL, that DPLA only needs a key, and that HathiTrust answers. cli.md says two-column PDFs read in stream order. L-006 (abridged sourcebook translations; read the original text) is committed from an earlier session's working copy.

### C-20261024-2 · 2026-10-24 · hw.py fetch: read a page into the page store without a dummy quote; long-s spellings
- because: L-012 (user request after the sawmill pack's scene extension)
- files: skills/historywright/scripts/hw_check.py (`fetch_page`, `long_s_spellings`), skills/historywright/scripts/hw.py (`fetch`), skills/historywright/references/cli.md (fetch), skills/historywright/SKILL.md (Step 4), skills/historywright-pack/SKILL.md (Step 2), tests/test_hw.py (class Fetch), tests/fixtures/http (longs-ocr.txt, one index row)
- `hw.py fetch <url>` stores a page in the run's page store and fetch log, as `verify quote` does, and writes its readable text to a `.txt` file to read; `--find` counts a word or phrase with snippets and also tries its long-s spellings ("fhot" for "shot"). Before this, caching a page meant running `verify quote` with a made-up quote, since `verify url` stores nothing. Step 2 of the pack skill also gives `verify quote` its real flags.

### C-20261024-1 · 2026-10-24 · The Mechanism template gets a Water path subsection; validate-pack fails on its placeholders
- because: L-011 (user request after the sawmill pack's scene extension)
- files: skills/historywright/scripts/hw_check.py (`WATER_TEMPLATE`, `MECHANISM_TEMPLATE`, `FILL_MARK`, `validate_pack`), skills/historywright-pack/SKILL.md (Step 4), skills/historywright-pack/references/contract.md (anachronism.md), skills/historywright-pack/references/mechanism-example.md (The water path), skills/historywright/references/cli.md (pack init, validate-pack), tests/test_hw.py (test_mechanism_template_has_water_path, test_water_path_placeholders_fail_until_filled)
- `pack init --mechanism` writes "### Water path (water-powered machines)" inside the Mechanism section: numbered items for the source (dam or weir and its spill), head race or flume, gate, where the water meets the wheel by type, turning direction and tail race, then three prohibitions (no water from the hub; no trough ending above an undershot wheel; the wheel sits in its race), each holding a `<fill: ...>` placeholder. validate-pack fails while any placeholder is left; deleting the subsection for a machine not driven by water still validates. The example adds the sawmill pack's filled water path, cited to Evans 1795, HABS and Fairbairn 1864.

### C-20261023-3 · 2026-10-23 · Registry: loc-habs searches the HABS/HAER/HALS collection; version 0.3.0
- because: R-20261023-1 (user request after the sawmill pack)
- files: skills/historywright-sources/references/registry.json (loc-habs; updated), skills/historywright-sources/references/eras.md (Colonial and modern Americas), skills/historywright-pack/SKILL.md (Step 3), skills/historywright-sources/SKILL.md and README.md and .claude-plugin/plugin.json (96 sources), .claude-plugin/plugin.json and skills/historywright/scripts/hw_net.py (version 0.3.0), tests/test_hw.py (test_loc_habs_source), tests/fixtures/http (loc-habs-sawmill.json, one index row)
- `hw.py src loc-habs "<subject>"` returns measured-drawing, photograph and data-page records of US buildings and machinery with their HABS call number, contents count and the 1024 px image, instead of digging them out of the general `loc` search.

### C-20261023-2 · 2026-10-23 · validate-pack fails on unedited templates; machine packs get a Mechanism section
- because: L-009, L-010 (user request after the sawmill pack)
- files: skills/historywright/scripts/hw_check.py (`validate_pack`, `_items`, `_section`, `MECHANISM_TEMPLATE`, `pack_init`, `check_sources`), skills/historywright/scripts/hw.py (`pack init --mechanism`), skills/historywright-pack/SKILL.md (Steps 1, 2 and 4), skills/historywright-pack/references/contract.md (manifest.json, anachronism.md), skills/historywright-pack/references/mechanism-example.md (new), skills/historywright/references/cli.md (pack init, validate-pack), tests/test_hw.py (test_validate_fails_on_unedited_templates, test_mechanism_section_required_when_flagged)
- An answer.md that still holds the template's placeholders and an anachronism.md with empty `- ` items now fail; numbered items count. `pack init --mechanism` sets `historywright.mechanism: true` and writes the "Mechanism: what drives what, and where it must sit" section; validate-pack then requires it to have items. Step 2 says to read pages through `hw.py verify quote` from the start, since curl and WebFetch reads are not in the fetch log. validate-pack on a fresh pack no longer crashes on the empty sources.json.

### C-20261023-1 · 2026-10-23 · Licence check anchored; add-ref refuses NC images in commercial packs and never overwrites a ref
- because: L-007, L-008 (user request after the sawmill pack)
- files: skills/historywright/scripts/hw_check.py (`NC_LICENCES`, `pack_add_ref`, `ref_slug`), skills/historywright-pack/references/contract.md (refs/index.json), skills/historywright/references/cli.md (pack add-ref), tests/test_hw.py (test_nc_licence_regex_is_anchored, test_add_ref_refuses_nc_image_in_commercial_pack, test_add_ref_keeps_tail_and_never_overwrites), tests/fixtures/http (tiny.png, one index row)
- "CC BY 4.0 licence" and "...de France" no longer read as non-commercial. add-ref refuses a non-commercial licence in a commercial pack before downloading anything. A long institution-plus-accession name keeps the accession's tail and a six-character hash; a name taken by another image gets `-2`, `-3`, and the same image added again replaces its own entry (`replaced: true`). The manifest's source list is keyed by file, so two images from one record page both stay.

### C-20261021-1 · 2026-10-21 · Registry: art sources from artwright; AIC needs its header; probe sends search headers
- because: R-20261021-1, artwright ruling R6
- files: skills/historywright-sources/references/registry.json (getty-provenance, museo-egizio, artnet-pdb, artprice, mutualart, invaluable, liveauctioneers, sothebys-results, christies-results, art-sales-index added; artic: access, search headers, notes; top notes: search headers), skills/historywright/scripts/hw.py (`cmd_probe`), tests/test_hw.py (test_probe_sends_search_headers), README.md and skills/historywright-sources/SKILL.md and .claude-plugin/plugin.json (95 sources)
- `src artic` works again: the Art Institute's API refuses requests without an `AIC-User-Agent` header, which the search block now sends, and `probe` sends a source's search headers too, so header-gated sources no longer read as blocked. The ten new entries are link-out (bulk-only, browse-only or paid), so provenance, Egyptian object and auction-price questions find where to look without hw.py querying sites whose terms forbid it.

### C-20261018-10 · 2026-10-18 · doi says when only the year differs; the South Asia era outline covers 185 BCE to 320 CE
- because: L-017, L-016 (the "who ruled India 2,000 years ago" question)
- files: skills/historywright/scripts/hw_sources.py (`match_record`, `doi_lookup`), skills/historywright/references/cli.md (doi), skills/historywright-sources/references/eras.md (South Asia), tests/test_hw.py (class DoiMatch), LEARNINGS.md (L-017, L-016)
- With title and author matching and only the year off, the warning tells the agent to read the year printed on the work instead of calling it a blend; the era outline names the kingdoms between the Maurya and the Gupta and warns that inscription eras such as the Azes era have disputed start years.

### C-20261018-9 · 2026-10-18 · Registry: Seshat is CC BY-SA 4.0, not non-commercial; WHG notes from the current docs
- because: R-20261018-4 (HANDOFF "Next" 2: the Seshat licence page and the WHG docs)
- files: skills/historywright-sources/references/registry.json (seshat: licence, notes; whg: notes)
- The pack licence gate reads Seshat as open (attribution and share-alike) instead of non-commercial; WHG's limits are unchanged and its notes name the source-licence endpoints.

### C-20261018-8 · 2026-10-18 · place search queries OpenHistoricalMap
- because: HANDOFF "Next" 2 (OHM queries in `hw.py place`); R-20261018-3
- files: skills/historywright/scripts/hw_sources.py (`_ohm`, `_ohm_year`, `PLACE_SOURCES`), skills/historywright/scripts/hw.py (`place --source`), skills/historywright-sources/references/registry.json (ohm), skills/historywright/SKILL.md (Step 3, Places), skills/historywright/references/cli.md (place search), tests/test_hw.py (test_ohm_place_years), tests/fixtures/http (ohm-roman-republic.json, two index rows)
- `--source ohm` asks OHM's Overpass API for features whose name or name:en is the query, keeps those that existed in `--year` (a negative year is BC; OHM's astronomical years are converted), and returns dates, kind, QID, centre and licence; a 429 says to wait 30 s. Not in `auto`: OHM is tier 3 and shares two slots per client.

### C-20261018-7 · 2026-10-18 · Quote checks read PDFs
- because: HANDOFF "Next" 2 (OpenAlex often links only a PDF; a PDF decoded as a web page made a real quote look absent); live trial in ai-docs/notes/2026-10-18-pdf-quotes.md
- files: skills/historywright/scripts/hw_pdf.py (new), skills/historywright/scripts/hw_check.py (`page_text`, `quote_in`, `verify_quote`), skills/historywright/scripts/hw.py (`doctor`), skills/historywright/SKILL.md (intro; "Open the cited source"), skills/historywright/references/cli.md (verify quote, doctor), AGENTS.md, tests/test_hw.py (class Pdf, four tests)
- A PDF body goes to pdftotext when it is on PATH, else to a stdlib reader (Flate streams, object streams, ToUnicode maps, TJ spacing, inline images skipped, 20 MB per stream); line-end hyphens match joined or not; for PDF text a quote of 20 or more letters may match with spacing ignored (drop caps, small caps); a PDF with no readable text answers `found: null` with the reason, so `verify sources` warns instead of failing; a miss from the built-in reader carries a note. `doctor` reports `pdftotext`.

### C-20261018-6 · 2026-10-18 · cal date reads Kalends, Nones, Ides and Hijri month names, labels AH in AH, writes circa as EDTF ~; src wayback drops repeated captures
- because: found while writing the wiki (ai-docs/notes/2026-10-18-github-wiki.md, "Facts verified"); R-20261018-2
- files: skills/historywright/scripts/hw_dates.py (`ah_parts`, `ah_range`, `ah_label`, `hijri_month`, `qualifier_of`, `_roman_day`, `parse_date`), skills/historywright/scripts/hw.py (`cal date`), skills/historywright/references/dates.md (rows Kalends, Islamic), skills/historywright/references/cli.md (cal date), skills/historywright-sources/references/registry.json (wayback: `collapse=digest`), tests/test_hw.py (three tests; refusals updated), tests/fixtures/http/index.json (the CDX fixture requires `collapse=digest`)
- Roman day counts are read with inclusive counting (a warning before 45 BC); Hijri month names in common English spellings, with an AH month giving its own days; `read_as` for an AH date is labelled in AH with the Western start beside it; `c.`, `ca.`, `circa`, `about` add `~` to the EDTF and a `qualifier`; the CDX search collapses adjacent identical captures.

### C-20261018-5 · 2026-10-18 · Project-scoped home: a .historywright folder in the working directory keeps its own cache
- because: T-20261018-1 and T-20261017-5 (eval runs shared the real cache, so an earlier run's entry ended a later run at Step 0); next-session prompt Step 1
- files: skills/historywright/SKILL.md (intro), skills/historywright/scripts/hw_net.py (`home_source`, `home`, `user_home`, `config_path`, pace file), skills/historywright/scripts/hw.py (DILA table, `doctor`, `keys`, help), skills/historywright/references/cli.md (lead paragraph), README.md (Privacy), tests/test_hw.py (test_project_home), evals/evals.json and evals/fixtures/project-home (the three action cases)
- Home is `HW_HOME`, else `./.historywright` when it exists, else `~/.historywright`; keys, the DILA table and the pace file stay in the user home (the pace stays per host across projects) unless the project folder has its own config.json; `doctor` reports `home_from` and `config`.
- The first A/B after this change (T-20261018-2) showed agents `cd` into the skill folder before running hw.py, so the project folder was never seen: SKILL.md (intro) now says to run hw.py by its full path from the working folder, and `doctor` reports `cwd_in_skill_folder` with a fix in `todo`.

### C-20261018-4 · 2026-10-18 · Keyless request paces held under each source's public limit
- because: R-20261018-1 (the owner's ruling on live keyless calls: no broken terms, no ban risk)
- files: skills/historywright-sources/references/registry.json (pace_s of wikidata, wikipedia, commons, openalex, crossref, internet-archive), skills/historywright/scripts/hw_net.py (DEFAULT_PACE)
- Wikimedia 0.35 s, OpenAlex 0.15 s, Crossref 0.2 s, archive.org 4 s; no other behaviour changes.

### C-20261018-3 · 2026-10-18 · Docs: the registry holds 85 sources; the README's Caesar lines are a summary; cli.md exit 2 and the missing options
- because: found while writing the wiki (ai-docs/notes/2026-10-18-github-wiki.md, inaccuracies 1 to 3)
- files: README.md (The skills; What a run looks like), .claude-plugin/plugin.json (description), skills/historywright-sources/SKILL.md (Files), skills/historywright/references/cli.md (lead paragraph; table rows wd search, wp refs, cache, verify quote, pack init, keys)
- "about 60 sources" became 85 (`hw.py lint`); the README says the four Caesar lines summarise the JSON; cli.md names the argparse exit 2 and lists `--lang`, `--limit`, `--max-age`, `--refetch`, `--name`, `--no-browser` and `keys status --offline`.

### C-20261018-2 · 2026-10-18 · cal date: suffix AUC and AH, AH years as their own range, refusals instead of silent misreadings
- because: found while writing the wiki (ai-docs/notes/2026-10-18-github-wiki.md): `cal date "709 AUC"` answered AD 709 (it is 45 BC), `"AH 1300"` gave the days of 1882 rather than those of AH 1300, and `"1 Muharram 1 AH"` and `"Ides of March 44 BC"` were misread with no warning
- files: skills/historywright/scripts/hw_dates.py (`parse_date`, `ah_year_range`), skills/historywright/scripts/hw.py (`cal date`), skills/historywright/references/dates.md (rows Kalends, AUC, Islamic), tests/test_hw.py (two tests)
- `709 AUC` and `1300 AH` read as the prefix forms; a year-only AH date covers its own 354 or 355 days, with an EDTF interval; AUC or AH in a form the parser cannot read, and Kalends, Nones or Ides, are refused with the form to use; other words the parser skips are listed in `notes`.

### C-20261018-1 · 2026-10-18 · HW_RECORD no longer writes key values into fixtures
- because: found while writing the wiki (ai-docs/notes/2026-10-18-github-wiki.md): `_record` wrote the raw URL as the fixture pattern, and `tests/check_skills.py` exempts `tests/fixtures/`, so a recording with a URL key (Smithsonian's `api_key`) would have committed it
- files: skills/historywright/scripts/hw_net.py (`record_pattern`, `_record`), tests/test_hw.py (test_record_pattern_hides_keys)
- The pattern is built from the redacted URL, with each hidden value matching any value on replay.

### C-20261017-1 · 2026-10-17 · Created: three skills, hw.py, the registry, the pack contract
- because: user request (Step 2 kickoff, ai-docs/next-session-prompt.md); R-20261017-1 to -27; L-001 to L-003
- files: skills/historywright (SKILL.md; references/method.md, answer-format.md, dates.md, cli.md; scripts/hw.py, hw_net.py, hw_dates.py, hw_sources.py, hw_check.py), skills/historywright-sources (SKILL.md; references/registry.json, eras.md, recipes.md), skills/historywright-pack (SKILL.md; references/contract.md), evals/evals.json, tests/, scripts/budget.py, README.md, RESEARCH.md
- Initial version, tier `moderate`, interval 30 days, one unit shared by the three skills (ai-docs/decisions/2026-10-17-step2-build.md). Every guard in the skills cites its `R-` finding. hw.py reads Wikidata's full statements, maps a Wikipedia sentence to its footnotes, searches gazetteers, OpenAlex, Crossref and any registry source, does dates with integer JDN arithmetic (DILA tables for East Asian eras), verifies URLs, quotes, DOIs, QIDs and source independence, and builds and validates packs.
