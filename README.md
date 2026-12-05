# Catch the Falling Stars

A small browser game built step by step with Claude Code, as a teaching example. Move the basket left and right to catch stars and dodge rocks.

## Play

Open `index.html` in any modern browser. No build step or libraries needed.

- Move the basket with the **left/right arrow keys** or **A / D**.
- Catch ⭐ for points. Dodge 🪨, each hit costs a life (you have 3).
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

## Git workflow

- One commit per milestone, for example `M1: skeleton and CONFIG`.
- Each milestone is tagged (`m1` to `m8`), so you can check out any stage with `git checkout m3`.
- Work happens directly on `main`.
