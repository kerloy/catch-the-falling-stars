# Plan: Project report in BIRT

Assumption: "birt tool" means **Eclipse BIRT** (Business Intelligence and Reporting Tools). A report there is an `.rptdesign` file (XML) that reads data from a data source and is rendered to HTML or PDF.

## Goal
A simple, readable report on the Catch the Falling Stars project, for colleagues learning Claude Code. One to two pages.

## Report contents
1. **Header:** title, date, repo link.
2. **Summary:** what the game is, tech (single HTML file, canvas, emoji), and the 2-life setting.
3. **Milestones table:** one row per milestone M1 to M8 with the tag, commit hash, date and message. Source: `git log`.
4. **Test results table:** milestone, check name, PASS/FAIL. Source: the headless test runs (about 60 checks).
5. **Acceptance criteria:** the 7 criteria from `requirements.md` and their status.
6. **Chart (optional):** checks passed per milestone.
7. **Deployment status:** local only, container planned (link to `deploy-plan.md`).

## Data approach
BIRT reads a **CSV flat file** data source, which is the simplest option and needs no database.
- `milestones.csv`: generated from `git log` and tags by a small script.
- `tests.csv`: written by the test harness (one row per check).
- `criteria.csv`: the 7 acceptance criteria and their status.

## Milestones

### R1. Set up BIRT
- Needs a **Java 17+ JDK** (not installed here) and BIRT. Two options:
  - **BIRT Report Designer** (Eclipse-based GUI) so you can open and edit the report.
  - **BIRT runtime** (zip with the report engine) so I can render reports from the command line.
- I would install the runtime and the JDK with winget and a download, and you install the designer if you want the GUI.
- **Check:** `java -version` works and a sample report renders to PDF.

### R2. Export the data
- Script (`reports/export_data.py`) writes the three CSV files into `reports/data/`.
- **Check:** the CSVs open cleanly and the milestone rows match `git log`.

### R3. Build the report design
- Create `reports/project-report.rptdesign` with a CSV data source and data sets, the layout above (header, summary, two tables, criteria list).
- I can write the XML directly and validate it by rendering with the runtime. You then open it in the Designer to adjust styling.
- **Check:** it opens in the Designer with no errors and shows the right tables.

### R4. Render
- Render to **PDF and HTML** with the runtime command line into `reports/output/`.
- **Check:** a person reads the PDF and the numbers agree with the repo (8 milestones, tests all passing).

### R5. Commit
- Commit the design, the export script, and the data files. Keep the rendered PDF out of git unless you want it in, since it is regenerated.
- Add a "Generate the report" section to `README.md`.

## Open questions
- **Where will BIRT run?** If your team already has a BIRT Designer or a BIRT server, tell me the version and I will match it. Otherwise I will use the latest runtime.
- **Output format:** PDF, HTML, or both? Default: both.
- **Who reads it:** colleagues in the workshop? I will write the summary for that audience unless you say otherwise.
- **Java:** it is not installed here, so R1 needs a download and install.

## Order
R1 → R2 → R3 → R4 → R5. One commit each, tagged `r1` to `r5`.

## What changed while building it
- **Data source:** the BIRT runtime ships no CSV driver, so the design uses BIRT's built-in *scripted* data source, which reads the CSV files with a small script. The CSV files are still the data.
- **Java 21:** BIRT 4.25 needs Java 21, not 17.
- **Rendering:** `genReport.bat` splits arguments at `=` and ignores everything after the 9th, so `build_report.py` calls BIRT's `ReportRunner` class directly.
- **Tests moved into the repo** (`tests/`), so the report's test data is reproducible by anyone.
- **Not committed:** `reports/data/` and `reports/output/` are generated, so they are git-ignored.
