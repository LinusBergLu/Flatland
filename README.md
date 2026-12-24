# Flatland

A text-based, multi-dimensional exploration game that runs entirely in your browser — no server-side game execution required.

Play it live: https://flatlandthegame.com/ (Version 1.1, slower but better scoring system and tries to find a path)

Play it live: https://flatlandthegame.com/Linus/ (Version 1.0, faster but worse scoring system)


## How it works

The game logic is written in Python (`main.py`) and runs client-side in the browser via [Pyodide](https://pyodide.org/) (Python compiled to WebAssembly). There's no server-side game process — everything you see happening in the game is executed locally on your machine.

- **Frontend**: plain HTML/CSS/JS (`index.html`, `game.js`) — handles rendering output, capturing player input, and bridging to the Python game engine running in Pyodide
- **Game engine**: `main.py` — the game itself, using sparse dict-keyed cell storage to support an expanding multi-dimensional board
- **High scores**: a small FastAPI backend (not included in this repo — see [Architecture](#architecture)) stores and serves the leaderboard via a `/api/scores` endpoint

## Running it locally

Because the game runs entirely client-side, you don't need Python installed locally to play — just a browser and a local web server (Pyodide needs to be served over HTTP, not opened as a local file).

1. Clone this repo
2. Serve the folder with any static file server, for example:
   ```bash
   python3 -m http.server 8000
   ```
3. Open `http://localhost:8000` in your browser

Note: without a backend running, score submission and the leaderboard won't work — the game itself will still be fully playable.

## Architecture

This repo contains the game itself (frontend + Python game logic). It does **not** include:
- The FastAPI high-score backend
- Database setup (MariaDB)
- Deployment/infrastructure config (Apache, Cloudflare Tunnel, etc.)

These are kept separate since they're specific to how the live site is hosted, not part of the game itself.

## Contributing

Contributions are welcome! Whether it's new game content, bug fixes, UI improvements, or performance tweaks to the board/cell storage:

1. Fork the repo
2. Create a branch for your change
3. Open a pull request with a short description of what you changed and why

If you're planning a larger change, feel free to open an issue first to discuss the approach.

## License

[MIT](LICENSE) — see the LICENSE file for details.
