// Same-origin API calls, since nginx proxies /api/ to the FastAPI backend.
// No need for an absolute URL - this works whether you're on localhost,
// your LAN IP, or your public domain via the Cloudflare Tunnel.
const API_BASE = "/api";
const outputEl = document.getElementById("output");
const statusEl = document.getElementById("status");
const inputEl = document.getElementById("cmd-input");
const sendBtn = document.getElementById("send-btn");
const leaderboardBody = document.getElementById("leaderboard-body");

function appendOutput(text) {
  if (!text) return;
  outputEl.textContent += text + "\n";
  outputEl.scrollTop = outputEl.scrollHeight;
}

async function submitScore(playerName, score) {
  try {
    const res = await fetch(`${API_BASE}/scores`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ player_name: playerName, score: score }),
    });
    if (!res.ok) throw new Error(`Server returned ${res.status}`);
    await loadLeaderboard(); // refresh the board after a new score lands
  } catch (err) {
    console.error("Failed to submit score:", err);
    appendOutput("[Could not save your score - check your connection]");
  }
}

async function loadLeaderboard() {
  try {
    const res = await fetch(`${API_BASE}/scores/top?limit=10`);
    if (!res.ok) throw new Error(`Server returned ${res.status}`);
    const scores = await res.json();
    if (scores.length === 0) {
      leaderboardBody.innerHTML = `<tr><td colspan="3">No scores yet - be the first!</td></tr>`;
      return;
    }
    leaderboardBody.innerHTML = scores
      .map((s, i) => `<tr><td>${i + 1}</td><td>${escapeHtml(s.player_name)}</td><td>${s.score}</td></tr>`)
      .join("");
  } catch (err) {
    console.error("Failed to load leaderboard:", err);
    leaderboardBody.innerHTML = `<tr><td colspan="3">Could not load high scores</td></tr>`;
  }
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}

async function main() {
  statusEl.textContent = "Loading Python runtime...";
  const pyodide = await loadPyodide({ indexURL: "/pyodide/" });
  statusEl.textContent = "Loading game...";

  // Fetch your son's game source and run it inside Pyodide.
  // Place the .py file at www/game/main.py (adjust the path below to match).
  const gameSource = await (await fetch("/game/main.py")).text();
  pyodide.runPython(gameSource);

  // The game exposes two bridge functions instead of blocking input()/print():
  //   start_session() -> JSON string, call once to begin
  //   send_command(cmd) -> JSON string, call with the player's next command
  // Each returns: { output, prompt, ended, score }
  //   output: text produced by this step, to append to the log
  //   prompt: the next question to show (e.g. "Action: "), or null if ended
  //   ended:  true once the play session has fully finished
  //   score:  a completed round's score if one just finished (else null) -
  //           this is when we ask for a name and submit to the leaderboard
  const startSession = pyodide.globals.get("start_session");
  const sendCommand = pyodide.globals.get("send_command");

  statusEl.textContent = "Ready.";
  inputEl.disabled = false;
  sendBtn.disabled = false;

  function applyStep(resultJson) {
    const r = JSON.parse(resultJson);
    if (r.output) appendOutput(r.output);

    if (r.score !== null && r.score !== undefined) {
      const playerName = window.prompt(
        `Round over! Score: ${r.score}/333. Enter your name for the leaderboard:`,
        "Player"
      );
      if (playerName) {
        submitScore(playerName.slice(0, 32), r.score);
      }
    }

    if (r.ended) {
      appendOutput("[Session ended. Reload the page to play again.]");
      inputEl.disabled = true;
      sendBtn.disabled = true;
    } else if (r.prompt) {
      appendOutput(r.prompt);
    }
  }

  applyStep(startSession());

  function handleCommand() {
    const cmd = inputEl.value;
    if (cmd === "") return;
    appendOutput("> " + cmd);
    inputEl.value = "";
    const result = sendCommand(cmd);
    applyStep(result);
  }

  sendBtn.addEventListener("click", handleCommand);
  inputEl.addEventListener("keydown", (e) => {
    if (e.key === "Enter") handleCommand();
  });
}

loadLeaderboard();
main().catch((err) => {
  console.error(err);
  statusEl.textContent = "Failed to load the game - check the console.";
});
