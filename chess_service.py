import chess
import chess.pgn
import io
import uuid
from dataclasses import dataclass, field

@dataclass
class Game:
    board: chess.Board = field(default_factory=chess.Board)
    user_color: chess.Color = chess.WHITE
    target_elo: int = 2000
    history: list[dict] = field(default_factory=list)

GAMES: dict[str, Game] = {}

def create_game(user_color: str, target_elo: int) -> tuple[str, Game]:
    game_id = str(uuid.uuid4())
    game = Game(user_color=chess.WHITE if user_color == "white" else chess.BLACK,
                target_elo=target_elo)
    GAMES[game_id] = game
    return game_id, game

def get_game(game_id: str) -> Game:
    game = GAMES.get(game_id)
    if not game:
        raise KeyError("Partida não encontrada ou expirada.")
    return game

def play_user_move(game: Game, uci: str) -> tuple[chess.Move, str]:
    try:
        move = chess.Move.from_uci(uci)
    except ValueError:
        raise ValueError("Formato de lance inválido.")
    if move not in game.board.legal_moves:
        raise ValueError("Esse lance é ilegal nesta posição.")
    san = game.board.san(move)
    fen_before = game.board.fen()
    game.board.push(move)
    game.history.append({"side": "user", "san": san, "uci": uci, "fen_before": fen_before})
    return move, san

def play_engine_move(game: Game, move: chess.Move) -> str:
    san = game.board.san(move)
    fen_before = game.board.fen()
    game.board.push(move)
    game.history.append({"side": "coach", "san": san, "uci": move.uci(), "fen_before": fen_before})
    return san

def pgn_text(game: Game) -> str:
    pgn_game = chess.pgn.Game()
    node = pgn_game
    board = chess.Board()
    for item in game.history:
        move = chess.Move.from_uci(item["uci"])
        node = node.add_variation(move)
        board.push(move)
    exporter = chess.pgn.StringExporter(headers=True, variations=False, comments=False)
    return pgn_game.accept(exporter)

def result(game: Game) -> str | None:
    return game.board.result(claim_draw=True) if game.board.is_game_over(claim_draw=True) else None
