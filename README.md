# Catch the Falling Stars

A small browser game built step by step with Claude Code, as a teaching example. Move the basket left and right to catch stars and dodge rocks.

## Play

Open `index.html` in any modern browser. No build step or libraries needed.

- Move the basket with the **left/right arrow keys** or **A / D**.
- Catch ⭐ for points. Dodge 🪨, each hit costs a life (you have 2).
- **Space** or **Enter** starts and restarts. The game speeds up as your score grows.
- Your best score is saved in the browser.

## Customise it

Everything tweakable is in the `CONFIG` block at the top of `index.html`. Edit a value, save, refresh. Or ask Claude to do it. Try these, one prompt each:

1. Swap the emojis for a new theme (space, ocean, food) and change the colours to match.
2. Make the game much easier or much harder, using only `CONFIG`.
3. Add a bonus gem 💎 that is rare and worth 5 points.
4. Add touch or mouse controls so it works on a phone.
5. Add sound effects when you catch a star or hit a rock.
6. Add a pause key (`P`).

## Project docs

- [requirements.md](requirements.md): what the game should do
- [plan.md](plan.md): the milestones (M1 to M8) we build it in

## Run the tests

The checks run the game in headless Chrome or Edge, so no Node or npm is needed:

```
python tests/run_tests.py
```

## Generate the report

`reports/project-report.rptdesign` is a [BIRT](https://eclipse.dev/birt/) report about this project (milestones, acceptance criteria and every test result). To build it as PDF and HTML:

1. Install a **JDK 21 or newer** (BIRT 4.25 does not run on Java 17) and set `JAVA_HOME`.
2. Download the **BIRT runtime** zip from the [BIRT downloads](https://download.eclipse.org/birt/updates/release/latest/) and unzip it. Set `BIRT_HOME` to the folder that contains `ReportEngine` (default: `~/birt/runtime`).
3. Run `python reports/build_report.py`. The files appear in `reports/output/`.

You can also open the `.rptdesign` in the BIRT Report Designer to change the layout. It reads CSV files from `reports/data/`, which the script generates.

## Git workflow

- One commit per milestone, for example `M1: skeleton and CONFIG`.
- Each milestone is tagged (`m1` to `m8`), so you can check out any stage with `git checkout m3`.
- Work happens directly on `main`.
