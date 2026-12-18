# BAUST Khulna Running Game

An endless runner made with [GDevelop](https://gdevelop.io). Run, jump over the cars, and beat your best score!

## Controls
- **Space / Up arrow / click / tap** - jump (the player runs automatically)

## Features
- Endless generated world
- Cars that get faster and more frequent as your score grows
- Game Over screen with score, best score and quick restart

## How to open
1. Install GDevelop (desktop or web).
2. Download this repo and put all the image files from `ASSETS.md` next to `game.json`
   (fonts + `RoomCheck.png` go in `assets/`).
3. Open `game.json` in GDevelop and press Play.
4. `python check_assets.py` tells you if any file is missing.

## Project files
- `game.json` - GDevelop project
- `ASSETS.md` - list of required images/fonts
- `required_files.txt` - file list used by `check_assets.py`

## Source art
`source-art/` has the original/high-res artwork (building, city strip, road, backgrounds). These are not loaded by the game.

## Play in the browser (`index.html`)
Open `index.html` (or host it for free: GitHub repo -> Settings -> Pages -> Deploy from branch `main` / root).
- Enter your name -> 3-2-1 countdown -> run!
- Obstacles: Car, CT Exam Paper, Mid Exam, Final Exam (costs 2 hearts), fake black hearts
- Collect 10 Attendance points = 8 seconds POWER (destroy every obstacle you touch)
- Red heart = +1 health. 0 health = "You are fail in your CGPA"
- Top 3 toppers + your score, Retake / Quit. Game gets faster the further you run.
- Leaderboard is saved in each player's browser (localStorage).
