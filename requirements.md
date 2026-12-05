# Catch the Falling Stars — Requirements

A small browser game, built as a teaching example for using Claude Code. Quick to build, fun to play, easy for anyone to customise.

## 1. Gameplay

- The player controls a basket at the bottom of the screen.
- Stars and rocks fall from the top at random horizontal positions.
- Catching a star: **+1 point**.
- Catching a rock: **lose 1 life**.
- Missed stars simply fall off-screen (no penalty). Missed rocks are dodged.
- The player starts with **2 lives**. The game ends at 0 lives.

## 2. Controls

- **Keyboard only.**
- Left Arrow / `A` moves the basket left; Right Arrow / `D` moves it right.
- The basket stays within the screen bounds.
- Space or Enter starts the game and restarts after game over.

## 3. Difficulty

- Difficulty **increases gradually** as the score rises: fall speed and spawn rate both go up.
- Increases are capped at a configurable maximum so the game stays playable.

## 4. Screens and UI

- **Start screen:** title, short instructions, "Press Space to start".
- **HUD during play:** current score, lives (shown as hearts), best score.
- **Game over screen:** final score, best score, "Press Space to play again".
- **High score** is persisted in the browser (`localStorage`).

## 5. Technical

- A **single `index.html`** file with inline CSS and JavaScript.
- Rendered on an HTML `<canvas>`; no libraries, frameworks or build step.
- Runs by opening the file in any modern browser.
- Sprites are **emoji**: basket 🧺, star ⭐, rock 🪨, life ❤️ (all configurable).
- Smooth animation via `requestAnimationFrame`, using delta time so speed is consistent across screens.
- Canvas has a fixed logical size, scaled to fit the window.

## 6. Customisation

A single, clearly commented **`CONFIG` object at the top of the script** holds every tweakable value, so colleagues can change the game by editing one block (or by asking Claude to):

- Title text and instruction text
- Emojis for basket, star, rock and life
- Background and text colours
- Starting lives
- Basket speed and size
- Initial fall speed, spawn rate and star/rock ratio
- Difficulty ramp (how fast it speeds up) and caps
- Points per star

No magic numbers elsewhere in the code: game logic reads from `CONFIG`.

## 7. Out of scope

- Touch/mouse controls, sound, power-ups, multiple levels, online leaderboards.
- These are good follow-up exercises for the workshop.

## 8. Acceptance criteria

1. Opening `index.html` shows the start screen; Space starts the game.
2. Arrow keys / A / D move the basket and it cannot leave the screen.
3. Catching stars raises the score; catching rocks removes a life.
4. At 0 lives the game over screen appears with the final and best score.
5. Best score survives a page reload.
6. The game visibly gets harder as the score increases.
7. Changing an emoji or colour in `CONFIG` changes the game with no other edits.
