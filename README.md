# PhD Ready — ESI Doctorat IA Concours Knowledge Vault

Structured, mathematically rigorous study vault and verification suite for the **ESI Algiers Doctorat LMD en Intelligence Artificielle** entrance exam, covering both written subjects:

1. **Algorithmique et complexité** (1h30)
2. **Apprentissage automatique** (2h00)

## Repository Structure

```text
Phd_Ready/
├── ESI_Concours_AI_2026_Upgraded/     # Open this folder as an Obsidian vault
│   ├── _Master_Index_and_Graph.md     # Master MOC & cross-track Mermaid architecture
│   ├── Build_Log.md                   # Source syllabus & gap-closure traceability
│   ├── 00_Mindmaps/                   # Mermaid mindmap & dependency graphs
│   ├── 01_Algorithmique_et_Complexite/
│   ├── 02_Apprentissage_Automatique/
│   └── 03_ESI_Concours_Practice/      # Timed mock problems with verified solutions
├── scripts/                           # Portable scraper, vault linter, and math checks
├── pyproject.toml
└── requirements.txt
```

## Using in Obsidian

1. Open **Obsidian** → **Open folder as vault** → select `ESI_Concours_AI_2026_Upgraded/`.
2. Start at [`_Master_Index_and_Graph.md`](ESI_Concours_AI_2026_Upgraded/_Master_Index_and_Graph.md) or browse the visual hubs inside `00_Mindmaps/`.
3. Enable Graph View to navigate prerequisite chains across `ALSDS`/`ALSDD`/`SFSD`, `1CS RO`/`THP`, `2CS CRP`/`TPGO`/`OPTM`, `MASD`, `ML`, `ANAD`, `TOAI`, and `MLA`.

## Running Automated Verification

Install dependencies and run the vault linter, mathematical assertion suite, and script/privacy tests from the repository root:

```bash
pip install -r requirements.txt

python scripts/verify_vault.py
python scripts/verify_math_checks.py
python scripts/test_scripts.py
```

You can also validate an external vault copy via `--vault`:

```bash
python scripts/verify_vault.py --vault /path/to/ESI_Concours_AI_2026_Upgraded
```

## Optional Curriculum Scraper

To re-fetch public resource indices from `tresor.cse.club` into a git-ignored `_sources/` folder:

```bash
python scripts/tresor_scraper.py
python scripts/download_high_yield.py
```
