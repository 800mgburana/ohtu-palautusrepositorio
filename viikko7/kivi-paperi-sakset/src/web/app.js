const moveNames = { k: "Kivi", p: "Paperi", s: "Sakset" };
const moveIcons = { k: "✊", p: "✋", s: "✌️" };
const mode = document.querySelector("#mode");
const buttons = [...document.querySelectorAll(".choice")];
const resultPanel = document.querySelector("#round-result");
const message = document.querySelector("#message");
const toast = document.querySelector("#toast");
let gameId;
let toastTimer;
let busy = false;
let playerOneMove;
let gameOver = false;

async function request(url, data) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const body = await response.json();
  if (!response.ok) throw new Error(body.error || "Jotain meni pieleen");
  return body;
}

function showToast(text) {
  toast.textContent = text;
  toast.classList.add("visible");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("visible"), 2600);
}

async function newGame() {
  try {
    const game = await request("/api/game", { mode: mode.value });
    gameId = game.id;
    playerOneMove = undefined;
    gameOver = false;
    buttons.forEach((button) => { button.disabled = false; });
    document.querySelector("#player-score").textContent = "0";
    document.querySelector("#opponent-score").textContent = "0";
    document.querySelector("#tie-score").textContent = "0";
    resultPanel.classList.remove("visible");
    document.querySelector("#player-hand").textContent = "—";
    document.querySelector("#opponent-hand").textContent = "—";
    message.className = "message";
    message.textContent = "";
    const opponent = mode.value === "players" ? "PELAAJA 2" : "TEKOÄLY";
    document.querySelector("#opponent-label").textContent = opponent;
    document.querySelector("#round-opponent-label").textContent = opponent;
    document.querySelector("#prompt").textContent = mode.value === "players" ? "Pelaaja 1, valitse siirto" : "Valitse kätesi";
  } catch (error) {
    showToast(error.message);
  }
}

async function play(move) {
  if (!gameId || busy || gameOver) return;
  if (mode.value === "players" && !playerOneMove) {
    playerOneMove = move;
    document.querySelector("#prompt").textContent = "Pelaaja 2, valitse siirto";
    message.textContent = "Pelaaja 1 valitsi. Pelaaja 2, valitse siirto.";
    return;
  }
  busy = true;
  buttons.forEach((button) => { button.disabled = true; });
  try {
    const firstMove = mode.value === "players" ? playerOneMove : move;
    const round = await request(`/api/game/${gameId}/move`, {
      move: firstMove,
      secondMove: mode.value === "players" ? move : undefined,
    });
    playerOneMove = undefined;
    document.querySelector("#player-hand").textContent = `${moveIcons[round.playerMove]} ${moveNames[round.playerMove]}`;
    document.querySelector("#opponent-hand").textContent = `${moveIcons[round.opponentMove]} ${moveNames[round.opponentMove]}`;
    document.querySelector("#player-score").textContent = round.score.player;
    document.querySelector("#opponent-score").textContent = round.score.opponent;
    document.querySelector("#tie-score").textContent = round.score.ties;
    resultPanel.classList.add("visible");
    const words = { win: "Kierros sinun!", loss: "Tällä kertaa vastustaja vei kierroksen.", tie: "Tasapeli — sama ajatus!" };
    message.textContent = words[round.result];
    message.className = `message ${round.result}`;
    if (round.gameOver) {
      gameOver = true;
      message.textContent = round.score.player > round.score.opponent ? "Voitit koko pelin!" : "Vastustaja voitti koko pelin.";
      message.className = `message ${round.result}`;
      document.querySelector("#prompt").textContent = "Peli päättyi";
    } else {
      document.querySelector("#prompt").textContent = "Seuraava kierros?";
    }
  } catch (error) {
    showToast(error.message);
  } finally {
    busy = false;
    buttons.forEach((button) => { button.disabled = gameOver; });
  }
}

buttons.forEach((button) => {
  button.addEventListener("click", () => play(button.dataset.move));
});

mode.addEventListener("change", newGame);
document.querySelector("#reset").addEventListener("click", newGame);
document.addEventListener("keydown", (event) => {
  if (event.target.matches("input, textarea, select") || event.target.isContentEditable) return;
  const keyMoves = { "1": "k", "2": "p", "3": "s" };
  const move = keyMoves[event.key];
  if (move) play(move);
});

newGame();
