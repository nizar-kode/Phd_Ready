# PhD Ready — ESI Doctorat IA Concours Knowledge Vault

Structured, intuitive, and mathematically rigorous study repository and verification suite for the **ESI Algiers Doctorat LMD en Intelligence Artificielle** entrance exam, organized strictly around the `9` target modules and weighted two-exam structure:

1. **Épreuve Commune — Algorithmique et complexité** (`Coefficient 1` · `25%` · `1h30 to 2h00`) — Core CS Foundations (Cycle Ingénieur / Licence–M1): `CRP`, `1CS RO`, `1CS THP`, `ALSDS`, `SFSD`
2. **Épreuve de Spécialité — Apprentissage automatique** (`Coefficient 3` · `75%` · `2h00 to 3h00`) — Advanced Master / Option-Specific (M1–M2): `ML`, `MASD`, `ANAD`, `TOAI`

## Repository Structure

```text
Phd_Ready/
├── ESI_Concours_AI_2026_Upgraded/     # GitHub-native Markdown study notes (relative links + GFM alerts)
│   ├── _Master_Index_and_Graph.md     # Master MOC & cross-track Mermaid architecture
│   ├── Build_Log.md                   # Source syllabus & verification traceability
│   ├── 00_Mindmaps/                   # Mermaid mindmap & dependency graphs
│   ├── 01_Algorithmique_et_Complexite/
│   ├── 02_Apprentissage_Automatique/
│   └── 03_ESI_Concours_Practice/      # Repeated concours topics audit & timed mock problems
├── scripts/                           # Vault linter (GitHub & Obsidian), exporter, and math checks
├── pyproject.toml
└── requirements.txt
```

## Navigating the Notes on GitHub

1. Start with the [Master Index & Knowledge Graph](ESI_Concours_AI_2026_Upgraded/_Master_Index_and_Graph.md).
2. Read the multi-year empirical breakdown in [Repeated Subjects & Lessons Across Past ESI Concours and Exams (2006–2026)](ESI_Concours_AI_2026_Upgraded/03_ESI_Concours_Practice/Concours_Repeated_Topics_Analysis.md).
3. Browse the visual mindmaps ([Complexity & Algorithms](ESI_Concours_AI_2026_Upgraded/00_Mindmaps/Complexity_and_Algorithms_Mindmap.md) | [Machine Learning Theory](ESI_Concours_AI_2026_Upgraded/00_Mindmaps/Machine_Learning_Theory_Mindmap.md)) and practice on the timed exam drills inside `03_ESI_Concours_Practice/`.

## Exporting Between Obsidian Format and GitHub Format

This repository stores **GitHub-native Markdown** (standard relative `[Label](path.md#anchor)` links and GitHub `[!NOTE]` / `[!TIP]` / `[!IMPORTANT]` alerts). To convert an Obsidian-formatted vault (`[[wikilinks]]` and Obsidian callouts) into GitHub format cleanly:

```bash
python scripts/sync_github_format.py --source /path/to/Obsidian/ESI_Concours_AI_2026_Upgraded
```

## Running Automated Verification

Install dependencies and run the dual-format vault linter, mathematical assertion suite, and script/privacy tests from the repository root:

```bash
pip install -r requirements.txt

python scripts/verify_vault.py --format github
python scripts/verify_math_checks.py
python scripts/test_scripts.py
```

You can also validate an external Obsidian-formatted copy via `--vault` and `--format obsidian`:

```bash
python scripts/verify_vault.py --vault /path/to/Obsidian/ESI_Concours_AI_2026_Upgraded --format obsidian
```

## Optional Curriculum Scraper

To re-fetch public resource indices from `tresor.cse.club` into a git-ignored `_sources/` folder:

```bash
python scripts/tresor_scraper.py
python scripts/download_high_yield.py
```
