# Games — Connect 4 & Flappy Bird

A Python game arcade featuring two playable games — a terminal-based **Connect 4** and a **Flappy Bird** clone built with Pygame — all launched from a single menu.

---

## Games

### 1. Connect 4
A two-player strategy game played in the terminal on a 6×6 grid.

- Each player picks a coloured emoji token (🔴 🟡 🔵 🟢)
- Players take turns dropping their token into a column; it falls to the lowest available row
- First player to align **4 tokens** in a row — horizontally, vertically, or diagonally — wins
- Wins are tracked across multiple rounds in the same session

### 2. Flappy Bird
A single-player arcade game rendered with Pygame.

- Press **Space** to make the bird jump and navigate through gaps in the pipes
- Gravity continuously pulls the bird downward
- Each pipe successfully cleared scores one point
- The game ends when the bird hits a pipe or flies off-screen
- Scores are tracked across multiple rounds in the same session

---

## Project Structure

```
Games/
│
├── main.py             # Entry point — game menu, Connect 4 logic, Flappy Bird logic
├── flappyworking.py    # (reserved / experimental)
│
├── background.jpg      # Flappy Bird background
├── bird.png            # Bird sprite (alternate)
├── bird1.png           # Bird sprite (in use)
├── pipe.png            # Pipe asset
├── game_starts.png     # Game start splash screen
├── go.png              # Game over screen (alternate)
├── go2.jpg             # Game over screen (in use)
├── game over.jpg       # Game over screen (alternate)
├── game over 1.png     # Game over screen (alternate)
└── img1.png            # Additional image asset
```

---

## Prerequisites

- Python 3.x
- Pygame

Install Pygame via pip:

```bash
pip install pygame
```

---

## How to Run

Run the game from the project root directory:

```bash
python main.py
```

All game assets (images) must be in the **same directory** as `main.py`.

---

## Menu Options

```
1. CONNECT 4      — Launch a two-player Connect 4 match
2. FLAPPY BIRD    — Launch a Flappy Bird session
3. CHECK SCORES   — View win/score totals for the current session
4. QUIT           — Exit the arcade
```

---

## Gameplay Notes

**Connect 4**
- The board is 6 columns × 6 rows (columns numbered 0–5)
- Both players enter their column choice each turn simultaneously
- No two players can choose the same colour token

**Flappy Bird**
- Window size: 600 × 512 px
- Frame rate: 32 FPS
- Pipe gap: 150 px; pipe speed increases are not implemented (consistent difficulty)
- Scores reset each new round but accumulate in the session scoreboard

> **Note:** Scores are stored in memory only. They reset when the program exits.
