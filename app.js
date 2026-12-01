// Em produção, troque pela URL pública do backend.
// Exemplo: const API_BASE = "https://sua-api.exemplo.com";
const API_BASE = "http://127.0.0.1:8000";

const boardEl = document.querySelector("#board");
const statusEl = document.querySelector("#status");
const messageEl = document.querySelector("#coach-message");
const historyEl = document.querySelector("#history");
const tagsEl = document.querySelector("#tags");
let gameId = null;
let fen = "start";
let selected = null;
let legalMoves = [];
let moveLog = [];
let orientation = "white";

const glyphs = {
  "K":"♔","Q":"♕","R":"♖","B":"♗","N":"♘","P":"♙",
  "k":"♚","q":"♛","r":"♜","b":"♝","n":"♞","p":"♟"
};
const startFen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1";

function parseFen(value) {
  const rows = value.split(" ")[0].split("/");
  const board = [];
  for (const row of rows) {
    const line = [];
    for (const char of row) {
      if (/\d/.test(char)) for (let i=0;i<Number(char);i++) line.push("");
      else line.push(char);
    }
    board.push(line);
  }
  return board;
}
function squareName(row,col){return "abcdefgh"[col] + (8-row);}
function renderBoard() {
  const matrix = parseFen(fen === "start" ? startFen : fen);
  boardEl.className = "board";
  boardEl.innerHTML = "";
  const rows = orientation === "white" ? [...Array(8).keys()] : [...Array(8).keys()].reverse();
  const cols = orientation === "white" ? [...Array(8).keys()] : [...Array(8).keys()].reverse();
  rows.forEach(r => cols.forEach(c => {
    const sq = document.createElement("button");
    sq.type = "button";
    sq.className = `square ${(r+c)%2===0?"light":"dark"}`;
    const name = squareName(r,c);
    if (selected === name) sq.classList.add("selected");
    if (legalMoves.includes(name)) sq.classList.add("legal");
    const piece = matrix[r][c];
    if (piece) {
      const span = document.createElement("span");
      span.className = "piece";
      span.textContent = glyphs[piece];
      sq.appendChild(span);
    }
    sq.addEventListener("click", () => onSquare(name, piece));
    boardEl.appendChild(sq);
  }));
}
function setMessage(text) { messageEl.innerHTML = ""; const p=document.createElement("p"); p.textContent=text; messageEl.appendChild(p); }
function setTags(tags=[]) { tagsEl.innerHTML=""; (tags.length?tags:["Observe a posição"]).forEach(t=>{const s=document.createElement("span");s.textContent=t;tagsEl.appendChild(s);});}
function updateHistory(userSan, coachSan) {
  if (userSan) moveLog.push(`Você: ${userSan}`);
  if (coachSan) moveLog.push(`Treinador: ${coachSan}`);
  historyEl.innerHTML="";
  moveLog.forEach(m=>{const li=document.createElement("li");li.textContent=m;historyEl.appendChild(li);});
}
async function api(path, body) {
  const response = await fetch(`${API_BASE}${path}`, {
    method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(body)
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.detail || "Erro na API.");
  return data;
}
async function newGame() {
  try {
    orientation = document.querySelector("#color").value;
    const elo = Number(document.querySelector("#elo").value || 2000);
    const data = await api("/api/games", {user_color:orientation,target_elo:elo});
    gameId=data.game_id; fen=data.fen; selected=null; legalMoves=[]; moveLog=[];
    historyEl.innerHTML=""; updateHistory(null,data.coach_move);
    renderBoard(); setMessage(data.feedback);
    statusEl.textContent = "Partida iniciada. Clique numa peça e depois na casa de destino.";
  } catch(e) { statusEl.textContent=e.message; }
}
async function onSquare(name, piece) {
  if (!gameId) return;
  if (!selected) {
    if (!piece) return;
    selected=name;
    // A validação completa ocorre no backend. A UI usa seleção simples.
    legalMoves=[];
    renderBoard();
    return;
  }
  if (selected===name) {selected=null;renderBoard();return;}
  const uci=selected+name;
  selected=null; renderBoard();
  try {
    statusEl.textContent="O treinador está pensando...";
    const data=await api("/api/move",{game_id:gameId,uci});
    fen=data.fen; renderBoard(); updateHistory(data.user_san,data.coach_san);
    setMessage(data.feedback);setTags(data.concept_tags);
    statusEl.textContent=data.game_over?`Partida encerrada: ${data.result}`:"Sua vez. Observe o último comentário antes de jogar.";
  } catch(e) {statusEl.textContent=e.message;}
}
document.querySelector("#new-game").addEventListener("click",newGame);
document.querySelector("#undo").addEventListener("click",()=>{selected=null;legalMoves=[];renderBoard();});
document.querySelector("#analyze").addEventListener("click",async()=>{
  if(!gameId)return;
  try{const data=await api("/api/analyze",{game_id:gameId});setMessage(data.message);statusEl.textContent="Revisão básica solicitada.";}
  catch(e){statusEl.textContent=e.message;}
});
fen=startFen;renderBoard();
