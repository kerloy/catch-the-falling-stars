# Catch the Falling Stars — Milestone Plan

Built in small stages so each one can be run, checked and committed on its own. This also makes a good walkthrough for teaching Claude Code: one prompt per milestone, then a quick review before moving on.

All work happens in a single file, `index.html` (see [requirements.md](requirements.md)).

**Working rhythm for every milestone:** ask Claude to do the milestone, open `index.html` in a browser, tick the checks, then move on. If something is off, describe what you saw and let Claude fix it.

---

## M1 — Skeleton and CONFIG

**Goal:** A page that loads and shows an empty, correctly scaled canvas.

- `index.html` with inline CSS and JS.
- Full `CONFIG` block at the top, with every value from requirements §6 and comments.
- Canvas with a fixed logical size, scaled to fit the window.
- Game loop using `requestAnimationFrame` and delta time. Background colour comes from `CONFIG`.

**Check:** Opening the file shows a coloured canvas that resizes with the window. Changing the background colour in `CONFIG` changes it.

**Teaches:** Starting from a spec, and the value of a config block.

---

## M2 — Basket and controls

**Goal:** A basket the player can move.

- Draw the basket emoji near the bottom.
- Left/Right arrows and A/D move it. Movement is smooth and uses delta time.
- The basket is clamped to the screen edges. Holding two opposite keys doesn't glitch.

**Check:** The basket moves smoothly, stops at both edges, and never leaves the screen.

**Teaches:** Small, testable steps. Reading what Claude wrote.

---

## M3 — Falling items

**Goal:** Stars and rocks fall.

- Spawn items at random x positions, with a timer driven by the `CONFIG` spawn rate.
- The star/rock ratio comes from `CONFIG`.
- Items fall at the configured speed and are removed once off-screen.

**Check:** A steady mix of stars and rocks falls, and the item list doesn't grow forever.

---

## M4 — Catching, score and lives

**Goal:** The game has rules.

- Collision detection between the basket and the items.
- Star caught: add points. Rock caught: lose a life.
- HUD shows score and hearts.
- Lives reaching 0 sets a game-over state (screen comes in M5).

**Check:** Catching works as in requirements §1. HUD updates immediately. Edge hits feel fair.

**Teaches:** Asking Claude to explain a design choice, such as the size of the hitbox.

---

## M5 — Game states and screens

**Goal:** A complete play loop.

- State machine: start, playing, game over.
- Start screen with title and instructions. Game over screen with final score.
- Space or Enter starts and restarts. State is fully reset on restart.

**Check:** You can play, die, restart and play again repeatedly without leftover items, score or lives.

---

## M6 — Difficulty ramp

**Goal:** The game gets harder.

- Fall speed and spawn rate increase with score, using the `CONFIG` ramp values.
- Both are capped by `CONFIG` maximums.

**Check:** A run at 0 points feels clearly slower than one at 30 points. The cap stops it becoming impossible.

**Teaches:** Tuning numbers by asking Claude to adjust `CONFIG`, not hunting through code.

---

## M7 — High score and polish

**Goal:** Finish the requirements.

- Best score saved in `localStorage` and shown on the HUD and game over screen.
- Handle `localStorage` being unavailable without crashing.
- Small polish: pause the game when the tab is hidden, and keep delta time capped so a long pause doesn't make items jump.
- Remove any hard-coded values still outside `CONFIG`.

**Check:** Best score survives a reload. Going through requirements §8 acceptance criteria passes 1–7.

---

## M8 — Customisation exercises (for colleagues)

**Goal:** Hand-off to the team. No new game code is required.

- Short "How to customise" comment near the top of `index.html`.
- Suggested exercises, each a single prompt to Claude:
  1. Swap the emojis for a new theme (space, ocean, food).
  2. Make the game much harder or easier using only `CONFIG`.
  3. Add a bonus gem worth 5 points.
  4. Add touch or mouse controls.
  5. Add sound effects.

**Check:** A colleague who didn't write the game can complete exercise 1 in a couple of minutes.

---

## Order and dependencies

M1 → M2 → M3 → M4 → M5 → M6 → M7 → M8

Each milestone depends on the one before it. M2 and M3 are independent of each other, but doing them in order keeps the demo easy to follow.

## Definition of done

All acceptance criteria in [requirements.md](requirements.md) §8 pass, and every tunable value lives in `CONFIG`.

## Suggested checkpoints

## Git workflow

The project is a git repo with a public GitHub remote (`catch-the-falling-stars`).

- After each milestone passes its check, commit with a message like `M3: falling items`.
- Tag the commit (`git tag m3`) and push with `git push --follow-tags`, so colleagues can check out any stage.
- Work directly on `main`. Branches are an optional extra for the customisation exercises in M8.

That gives everyone a safe point to go back to when an experiment goes wrong.
