# Startup prompt: schema rework, option 1 (claim-qualifier table)

Paste this into a new conversation in the "Who Numbered the Crusades?" project.

---

We're starting the schema rework for the crusade-numbering database. This conversation does **option 1 only**: a claim-qualifier table. Option 2 (referents) comes later, and option 3 (witnesses) is not scheduled. Don't build either of them here, but don't make choices that block them.

**Repo.** `who-numbered-the-crusades-` (public; never commit the 2022 manuscript). PRs #2–#9 are a stack that has not been merged into `main`; branch `schema-qualifiers` from the top of the stack (`strand-e-eighteenth-century`), unless the author has merged the stack by then, in which case branch from `main`.

**Read first, in this order:**
1. `notes/schema-rework-scope.md`, the plan. Its option 1 section is the spec to build from.
2. `notes/schema-oddities.md`, the 18 cases. Rows 2, 3, 4, 5, 12, 13, 16 and 18 are the acceptance tests.
3. `scripts/make_datapackage.py` (vocabularies), `scripts/validate.py` and `scripts/derive_from_claims.py`. The derive script should not need changes; confirm that.
4. `data/claims.csv` (columns only, plus the rows named in the oddities), `data/strand_e/claim_attrs.csv` and `data/strand_e/claim_loci.csv`.

**Steps:**
1. **Vocabulary.** Review the proposed qualifier list against the 18 cases. Propose changes as 2–3 options with trade-offs where there is a real choice, then fix the list. Decide what happens to `count = reported` and `count = aside`, and confirm that `unit_term` and `naming_mode` stay in `claim_attrs`.
2. **Table and schema.** Create `data/claim_qualifiers.csv`, add it with its vocabulary to `make_datapackage.py`, and add the checks to `validate.py`.
3. **Back-fill.** First, qualifiers for every claim named in the oddity rows. Then run a regex pass over `claims.notes` to propose candidates for rank words, "reported", "custom/ordinairement/gewöhnlich/commonly", "margin ... text", "dated ... in print" and similar, and confirm each candidate by reading the note. Log what was proposed and what was accepted.
4. **Acceptance.** For each acceptance row, write the query (pandas or SQL over the CSVs) that answers it without reading `notes`, and put the queries in `scripts/queries/qualifiers.py`.
5. **Regression.** `derive_from_claims.py` then `validate.py` must show 0 errors, and `numberings.csv` must not change. Show the diff.
6. **Documentation.** Update the data-model doc (`docs/design/` holds `data-model-v2`; add a v2.1 section or file), `docs/DECISIONS.md` and `docs/RESEARCH_LOG.md`. Add a "status" column to the oddity rows that option 1 resolves.
7. Commit and open a PR. Keep the project docs in step with the repo: read a project doc before overwriting it.

**Standing rules:**
- US spelling. Direct, prose-forward responses.
- Give 2–3 options with trade-offs at real decision points.
- Log every search, including negatives.
- Commit messages end with the Co-Authored-By and Claude-Session lines; PR bodies end with the Claude Code line and the session URL.

**Out of scope:** new research rows, referents, editions and translations as entities, and any change to how slots are computed.
